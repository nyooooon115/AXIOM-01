# -*- coding: utf-8 -*-
"""AXIOM-01 Colab helper (pure Python, no third-party imports).

Importable on Google Colab and on Windows (for local tests).
The notebooks only call these functions; the real work lives in repo scripts.

Self-test (non-Colab parts only):
    python colab/scripts/axiom_colab.py

Security rules implemented here:
  * The GitHub token is read from Colab Secrets (GITHUB_TOKEN) only when needed,
    is never printed, never written to a file and never left in a remote URL.
  * Nothing paid is ever started or requested.
"""
import base64
import datetime
import glob
import hashlib
import io
import json
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import zipfile

PINNED_BLENDER = "5.3.0"
AXIOM_REPO = "nyooooon115/AXIOM-01"
CONTENT = "/content"
REPO_DIR = "/content/AXIOM-01"
DRIVE_ROOT = "/content/drive/MyDrive"
DRIVE_OUT = "/content/drive/MyDrive/AXIOM-01/out"
FALLBACK_OUT = "/content/axiom_out"
BLENDER_URL_TMPL = ("https://download.blender.org/release/Blender{major_minor}/"
                    "blender-{version}-linux-x64.tar.xz")
BLENDER_MIN_BYTES = 300 * 1000 * 1000  # the real archive is about 388 MB

# Exact list to be confirmed on the first real Colab run (not yet verified there).
APT_PACKAGES = ["libxi6", "libxxf86vm1", "libxfixes3", "libxrender1",
                "libgl1", "libegl1", "libsm6", "libxkbcommon0"]

# stage -> repo-relative script (forward slashes). input_candidates: earlier stages
# whose AXIOM-01_<stage>.blend is opened as the starting file when it exists
# (convention, to be confirmed with the stage scripts).
STAGES = {
    "benchmark": {"script": "colab/scripts/bench_blender.py", "inputs": []},
    "design_preview": {"script": "design/tools/build_concepts.py", "inputs": []},
    "build": {"script": "blender/scripts/build_model.py", "inputs": []},
    "materials": {"script": "blender/scripts/build_materials.py", "inputs": ["build"]},
    "bake": {"script": "blender/scripts/bake_textures.py", "inputs": ["materials", "build"]},
    "render": {"script": "blender/scripts/render_views.py", "inputs": ["bake", "materials", "build"]},
    "validate": {"script": "validation/check_model.py", "inputs": ["bake", "materials", "build"]},
    "export": {"script": "blender/scripts/export_fbx.py", "inputs": ["bake", "materials", "build"]},
}

_BLENDER_VERSION_SEEN = None  # filled by ensure_blender()


# --------------------------------------------------------------------------- basics
def in_colab():
    return bool(os.environ.get("COLAB_RELEASE_TAG") or "google.colab" in sys.modules
                or os.environ.get("COLAB_GPU") is not None)


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _run_capture(cmd, timeout=60, env=None):
    """Run a command, return (exit_code, text). Never raises."""
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=timeout, env=env)
        return p.returncode, p.stdout.decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, e)


def _ram_bytes():
    try:
        with open("/proc/meminfo", "r") as f:
            for line in f:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) * 1024
    except Exception:  # noqa: BLE001
        pass
    if os.name == "nt":
        try:
            import ctypes

            class MS(ctypes.Structure):
                _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong),
                            ("tp", ctypes.c_ulonglong), ("ap", ctypes.c_ulonglong),
                            ("tpf", ctypes.c_ulonglong), ("apf", ctypes.c_ulonglong),
                            ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong),
                            ("ae", ctypes.c_ulonglong)]
            ms = MS()
            ms.l = ctypes.sizeof(MS)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)):
                return int(ms.tp)
        except Exception:  # noqa: BLE001
            pass
    return None


def _cpu_model():
    try:
        with open("/proc/cpuinfo", "r") as f:
            for line in f:
                if line.lower().startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except Exception:  # noqa: BLE001
        pass
    return platform.processor() or None


def gpu_info():
    """Return list of {name, vram_mb, driver} via nvidia-smi, or [] when no GPU."""
    if not shutil.which("nvidia-smi"):
        return []
    code, text = _run_capture(["nvidia-smi", "--query-gpu=name,memory.total,driver_version",
                               "--format=csv,noheader,nounits"], timeout=30)
    gpus = []
    if code != 0:
        return gpus
    for line in text.strip().splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 3:
            try:
                vram = int(float(parts[1]))
            except ValueError:
                vram = None
            gpus.append({"name": parts[0], "vram_mb": vram, "driver": parts[2]})
    return gpus


def has_gpu():
    return len(gpu_info()) > 0


def hardware_report():
    """Dict with what can be read; unknown values are None (never fails)."""
    disk_path = CONTENT if os.path.isdir(CONTENT) else os.getcwd()
    try:
        du = shutil.disk_usage(disk_path)
        disk = {"path": disk_path, "free_gb": round(du.free / 1e9, 1),
                "total_gb": round(du.total / 1e9, 1)}
    except Exception:  # noqa: BLE001
        disk = None
    ram = _ram_bytes()
    gpus = gpu_info()
    return {
        "timestamp": _now(),
        "in_colab": in_colab(),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu_model": _cpu_model(),
        "cpu_cores": os.cpu_count(),
        "ram_gb": round(ram / 1e9, 1) if ram else None,
        "gpus": gpus,
        "gpu_present": bool(gpus),
        "disk": disk,
        "drive_mounted": os.path.isdir(DRIVE_ROOT),
    }


def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


# --------------------------------------------------------------------------- Blender
def blender_dir(version=PINNED_BLENDER, root=CONTENT):
    return os.path.join(root, "blender-%s-linux-x64" % version)


def blender_bin(version=PINNED_BLENDER, root=CONTENT):
    return os.path.join(blender_dir(version, root), "blender")


def ensure_apt_packages(packages=None):
    """Install the apt packages headless Blender needs (Linux/Colab only)."""
    packages = packages or APT_PACKAGES
    if not (sys.platform.startswith("linux") and shutil.which("apt-get")):
        print("apt-get not available here; skipping apt packages.")
        return False
    code, text = _run_capture(["apt-get", "install", "-y", "-qq"] + list(packages), timeout=900)
    if code != 0:
        print("WARNING: apt-get install exit code %s. Last lines:\n%s" % (code, text[-800:]))
        return False
    print("apt packages installed: " + " ".join(packages))
    return True


def _safe_tar_members(tar, dest):
    dest_real = os.path.realpath(dest)
    for m in tar.getmembers():
        target = os.path.realpath(os.path.join(dest, m.name))
        if not (target == dest_real or target.startswith(dest_real + os.sep)):
            raise RuntimeError("unsafe path in archive: %s" % m.name)
        if m.islnk() or m.issym():
            link = os.path.realpath(os.path.join(os.path.dirname(target), m.linkname))
            if not (link == dest_real or link.startswith(dest_real + os.sep)):
                raise RuntimeError("unsafe link in archive: %s" % m.name)
        yield m


def ensure_blender(version=PINNED_BLENDER, root=CONTENT):
    """Download + extract Blender (pinned). Skips when already present. Returns binary path."""
    global _BLENDER_VERSION_SEEN
    binary = blender_bin(version, root)
    if not os.path.isfile(binary):
        if not sys.platform.startswith("linux"):
            raise RuntimeError("ensure_blender downloads the Linux build; run it on Colab only.")
        ensure_apt_packages()
        major_minor = ".".join(version.split(".")[:2])
        url = BLENDER_URL_TMPL.format(major_minor=major_minor, version=version)
        os.makedirs(root, exist_ok=True)
        fd, tmp = tempfile.mkstemp(suffix=".tar.xz", dir=root)
        os.close(fd)
        try:
            print("Downloading %s ..." % url)
            t0 = time.time()
            with urllib.request.urlopen(url, timeout=120) as r, open(tmp, "wb") as out:
                shutil.copyfileobj(r, out, 1 << 20)
            size = os.path.getsize(tmp)
            if size < BLENDER_MIN_BYTES:
                raise RuntimeError("download too small (%d bytes); expected > %d" % (size, BLENDER_MIN_BYTES))
            print("Downloaded %.0f MB in %.0f s; extracting ..." % (size / 1e6, time.time() - t0))
            with tarfile.open(tmp, "r:xz") as tar:
                tar.extractall(root, members=list(_safe_tar_members(tar, root)))
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        if not os.path.isfile(binary):
            raise RuntimeError("Blender binary not found after extract: %s" % binary)
        try:
            os.chmod(binary, 0o755)
        except OSError:
            pass
    code, text = _run_capture([binary, "--version"], timeout=180)
    first = text.strip().splitlines()[0] if text.strip() else ""
    if code != 0 or version not in first:
        print("WARNING: 'blender --version' exit=%s output=%r. If a shared library is missing, "
              "the apt package list (APT_PACKAGES) must be extended." % (code, text[-300:]))
    else:
        _BLENDER_VERSION_SEEN = first
        print("Blender ready: %s" % first)
    return binary


# --------------------------------------------------------------------------- repository
def _scrub(text, secrets):
    for s in secrets:
        if s:
            text = text.replace(s, "***")
    return text


def _get_token():
    """GITHUB_TOKEN from Colab Secrets or None. Never printed."""
    try:
        from google.colab import userdata  # type: ignore
        tok = userdata.get("GITHUB_TOKEN")
        return tok or None
    except Exception:  # noqa: BLE001
        return None


def clone_with_token(slug, dest, token):
    """git clone using an http.extraheader passed via environment (not argv, not a file)."""
    plain_url = "https://github.com/%s.git" % slug
    header = "Authorization: Basic " + base64.b64encode(
        ("x-access-token:" + token).encode()).decode()
    env = dict(os.environ)
    env.update({"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "http.extraheader",
                "GIT_CONFIG_VALUE_0": header, "GIT_TERMINAL_PROMPT": "0"})
    code, text = _run_capture(["git", "clone", "--depth", "1", plain_url, dest], timeout=900, env=env)
    text = _scrub(text, [token, header, base64.b64encode(("x-access-token:" + token).encode()).decode()])
    if code == 0:
        _run_capture(["git", "-C", dest, "remote", "set-url", "origin", plain_url])
        return True, text
    return False, text


def _extract_repo_zip(zip_path, repo_dir):
    """Extract an uploaded repo zip so that repo_dir/colab/scripts/axiom_colab.py exists."""
    tmp = tempfile.mkdtemp(prefix="axiom_unzip_", dir=os.path.dirname(repo_dir) or None)
    try:
        with zipfile.ZipFile(zip_path) as z:
            base = os.path.realpath(tmp)
            for n in z.namelist():
                t = os.path.realpath(os.path.join(tmp, n))
                if not (t == base or t.startswith(base + os.sep)):
                    raise RuntimeError("unsafe path in zip: %s" % n)
            z.extractall(tmp)
        marker = os.path.join("colab", "scripts", "axiom_colab.py")
        root = None
        for cand in [tmp] + [os.path.join(tmp, d) for d in sorted(os.listdir(tmp))]:
            if os.path.isfile(os.path.join(cand, marker)):
                root = cand
                break
        if root is None:
            raise RuntimeError("zip does not contain %s (checked top level and one folder down)" % marker)
        if os.path.isdir(repo_dir):
            shutil.rmtree(repo_dir)
        shutil.move(root, repo_dir)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return repo_dir


def _repo_ready(repo_dir):
    return os.path.isfile(os.path.join(repo_dir, "colab", "scripts", "axiom_colab.py"))


def ensure_repo(repo_dir=REPO_DIR, slug=AXIOM_REPO, method="auto", interactive=True):
    """Make repo_dir available. Order: (a) already there, (b) zip, (c) git clone with a token.

    method: "auto" | "zip" | "git".
    auto = existing folder; zip already in /content (AXIOM*.zip); token in Colab Secrets
    -> clone; else (interactive only) the Colab upload dialog for a zip.
    """
    if _repo_ready(repo_dir):
        print("Repo already present: %s" % repo_dir)
        return repo_dir
    parent = os.path.dirname(repo_dir) or "."
    if method in ("auto", "zip"):
        zips = sorted(glob.glob(os.path.join(parent, "AXIOM*.zip")) + glob.glob(os.path.join(parent, "axiom*.zip")))
        for z in dict.fromkeys(zips):
            try:
                _extract_repo_zip(z, repo_dir)
                print("Repo extracted from %s" % z)
                return repo_dir
            except Exception as e:  # noqa: BLE001
                print("Zip %s unusable: %s" % (z, e))
    if method in ("auto", "git"):
        token = _get_token()
        if token:
            ok, text = clone_with_token(slug, repo_dir, token)
            token = None
            if ok and _repo_ready(repo_dir):
                print("Repo cloned from %s (token not stored; remote URL is plain https)." % slug)
                return repo_dir
            print("git clone failed:\n%s" % text[-600:])
        else:
            print("No GITHUB_TOKEN in Colab Secrets (or notebook access not granted).")
    if method in ("auto", "zip") and interactive and in_colab():
        try:
            from google.colab import files  # type: ignore
            old = os.getcwd()
            os.makedirs(parent, exist_ok=True)
            os.chdir(parent)
            try:
                print("Select the repository zip in the dialog (e.g. AXIOM-01.zip).")
                up = files.upload()
            finally:
                os.chdir(old)
            for name in up:
                if name.lower().endswith(".zip"):
                    _extract_repo_zip(os.path.join(parent, name), repo_dir)
                    print("Repo extracted from uploaded %s" % name)
                    return repo_dir
        except Exception as e:  # noqa: BLE001
            print("Upload route failed: %s" % e)
    raise RuntimeError("Repository not available at %s. Upload a zip to /content, or add the "
                       "GITHUB_TOKEN secret and allow notebook access." % repo_dir)


# --------------------------------------------------------------------------- outputs
def mount_drive():
    """Ask Colab to mount Drive. The user approves the dialog; nothing is done silently."""
    if not in_colab():
        print("Not on Colab: Drive mount skipped.")
        return False
    from google.colab import drive  # type: ignore
    drive.mount("/content/drive")
    return os.path.isdir(DRIVE_ROOT)


def ensure_out_dir(drive_root=DRIVE_ROOT, fallback=FALLBACK_OUT):
    if os.path.isdir(drive_root):
        out = os.path.join(drive_root, "AXIOM-01", "out")
        print("Outputs go to Google Drive: %s" % out)
    else:
        out = fallback
        print("WARNING / 警告: Google Drive is NOT mounted. Outputs go to %s and will be LOST "
              "when the session disconnects. Mount Drive (setup.ipynb) to keep them. / "
              "Drive が未接続です。出力は切断時に消えます。" % out)
    os.makedirs(out, exist_ok=True)
    return out


def ensure_session(interactive=True):
    """Restore everything a notebook needs. Safe to re-run. Returns dict of paths."""
    repo = ensure_repo(interactive=interactive)
    blender = ensure_blender()
    out = ensure_out_dir()
    gpu = has_gpu()
    if not gpu:
        print("No GPU detected: CPU fallback, low resolution (S-05).")
    return {"repo": repo, "blender": blender, "out_dir": out, "gpu": gpu, "colab": in_colab(),
            "blender_version": _BLENDER_VERSION_SEEN}


# --------------------------------------------------------------------------- manifest
def manifest_path(out_dir):
    return os.path.join(out_dir, "manifest_colab.json")


def _load_manifest(out_dir):
    p = manifest_path(out_dir)
    if os.path.isfile(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"schema": 1, "records": []}


def record_artifact(out_dir, path, stage, extra=None):
    """Append {path, bytes, sha256, stage, blender, timestamp} to manifest_colab.json."""
    rel = os.path.relpath(path, out_dir) if os.path.realpath(path).startswith(
        os.path.realpath(out_dir) + os.sep) else path
    rec = {
        "path": rel.replace("\\", "/"),
        "bytes": os.path.getsize(path),
        "sha256": sha256_file(path),
        "stage": stage,
        "blender_version": _BLENDER_VERSION_SEEN or ("pinned " + PINNED_BLENDER),
        "timestamp": _now(),
    }
    if extra:
        rec["extra"] = extra
    data = _load_manifest(out_dir)
    data["records"].append(rec)
    p = manifest_path(out_dir)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, p)
    return rec


def record_dir(out_dir, subdir, stage, skip_unchanged=True):
    """Record every file under out_dir/subdir (re-run safe: unchanged files are skipped)."""
    base = os.path.join(out_dir, subdir)
    latest = {r["path"]: r for r in _load_manifest(out_dir)["records"]}
    recs = []
    for root, _dirs, names in os.walk(base):
        for n in sorted(names):
            p = os.path.join(root, n)
            rel = os.path.relpath(p, out_dir).replace("\\", "/")
            if skip_unchanged and rel in latest and latest[rel]["sha256"] == sha256_file(p):
                continue
            recs.append(record_artifact(out_dir, p, stage))
    for r in recs:
        print("%-60s %10d  %s" % (r["path"], r["bytes"], r["sha256"][:16]))
    print("%d file(s) recorded in %s" % (len(recs), manifest_path(out_dir)))
    return recs


def verify_manifest(out_dir):
    """Re-check the latest record per path. Returns {items:[...], ok, missing, changed}."""
    latest = {}
    for r in _load_manifest(out_dir)["records"]:
        latest[r["path"]] = r
    items = []
    for rel, r in sorted(latest.items()):
        p = rel if os.path.isabs(rel) else os.path.join(out_dir, rel)
        if not os.path.isfile(p):
            status = "missing"
        elif sha256_file(p) != r["sha256"]:
            status = "changed"
        else:
            status = "ok"
        items.append({"path": rel, "stage": r.get("stage"), "bytes": r.get("bytes"), "status": status})
    return {"items": items,
            "ok": sum(i["status"] == "ok" for i in items),
            "missing": sum(i["status"] == "missing" for i in items),
            "changed": sum(i["status"] == "changed" for i in items)}


# --------------------------------------------------------------------------- run
def run_blender(script, args=None, blend=None, timeout=3600, blender=None, log_path=None, tail_lines=40):
    """Run Blender headless. Returns {exit_code, log_tail, log_path, seconds, timed_out, error}."""
    blender = blender or blender_bin()
    cmd = [blender, "--background", "--factory-startup"]
    if blend:
        cmd.append(blend)
    cmd += ["--python", script, "--"] + [str(a) for a in (args or [])]
    if not log_path:
        log_path = os.path.join(tempfile.gettempdir(), "axiom_blender_%d.log" % int(time.time()))
    os.makedirs(os.path.dirname(log_path) or ".", exist_ok=True)
    res = {"exit_code": None, "log_tail": "", "log_path": log_path, "seconds": None,
           "timed_out": False, "error": None}
    t0 = time.time()
    try:
        with open(log_path, "wb") as lf:
            proc = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT)
            try:
                res["exit_code"] = proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                res["timed_out"] = True
                res["error"] = "timeout after %s s" % timeout
    except Exception as e:  # noqa: BLE001
        res["error"] = "%s: %s" % (type(e).__name__, e)
    res["seconds"] = round(time.time() - t0, 1)
    try:
        with open(log_path, "r", encoding="utf-8", errors="replace") as f:
            res["log_tail"] = "".join(f.readlines()[-tail_lines:])
    except OSError:
        pass
    return res


def _stage_args(stage, out_dir, gpu):
    sdir = os.path.join(out_dir, stage)
    if stage == "benchmark":
        return ["--out", sdir, "--label", "colab"]
    if stage == "design_preview":
        return ["--concepts", "all", "--out", sdir, "--views", "hero,side", "--quality", "preview"]
    args = ["--out", sdir]
    if stage in ("bake", "render"):
        args += ["--device", "gpu" if gpu else "cpu", "--quality", "normal" if gpu else "low"]
    return args


def run_stage(stage, out_dir=None, repo=None, extra_args=None, blend=None, timeout=3600, blender=None):
    """Run one stage script. Never pretends: missing script -> status 'not_implemented'."""
    if stage not in STAGES:
        raise ValueError("unknown stage %r; choose from %s" % (stage, sorted(STAGES)))
    repo = repo or REPO_DIR
    out_dir = out_dir or ensure_out_dir()
    rel = STAGES[stage]["script"]
    script = os.path.join(repo, *rel.split("/"))
    result = {"stage": stage, "script": rel, "status": None, "exit_code": None,
              "log_tail": "", "log_path": None, "out_dir": os.path.join(out_dir, stage), "blend": None}
    if not os.path.isfile(script):
        print("STAGE NOT IMPLEMENTED YET: %s (%s)" % (stage, rel))
        result["status"] = "not_implemented"
        return result
    if blend is None:
        for prev in STAGES[stage]["inputs"]:
            cand = os.path.join(out_dir, prev, "AXIOM-01_%s.blend" % prev)
            if os.path.isfile(cand):
                blend = cand
                break
        if STAGES[stage]["inputs"] and blend is None:
            print("NOTE: no input .blend from earlier stages (%s) found under %s; running without one."
                  % (", ".join(STAGES[stage]["inputs"]), out_dir))
    result["blend"] = blend
    gpu = has_gpu()
    if stage in ("bake", "render") and not gpu:
        print("No GPU: CPU fallback at low resolution.")
    os.makedirs(result["out_dir"], exist_ok=True)
    args = _stage_args(stage, out_dir, gpu) + list(extra_args or [])
    log = os.path.join(out_dir, "logs", "%s_%s.log" % (stage, time.strftime("%Y%m%d_%H%M%S")))
    r = run_blender(script, args, blend=blend, timeout=timeout, blender=blender, log_path=log)
    result.update({"exit_code": r["exit_code"], "log_tail": r["log_tail"], "log_path": r["log_path"],
                   "seconds": r["seconds"]})
    result["status"] = "ok" if r["exit_code"] == 0 and not r["error"] else "failed"
    if r["error"]:
        result["error"] = r["error"]
    print("Stage %s: %s (exit=%s, %.0f s). Log: %s" % (stage, result["status"], r["exit_code"],
                                                       r["seconds"] or 0, log))
    if result["status"] != "ok":
        print(r["log_tail"][-1500:])
    return result


# --------------------------------------------------------------------------- display
def list_files(directory, exts=None):
    out = []
    for root, _d, names in os.walk(directory):
        for n in sorted(names):
            if not exts or n.lower().endswith(tuple(exts)):
                out.append(os.path.join(root, n))
    return out


def show_images(directory, limit=12, width=480):
    """Show PNG/JPG files in a notebook (IPython). Prints names when IPython is absent."""
    files = list_files(directory, (".png", ".jpg", ".jpeg"))[:limit]
    if not files:
        print("No images found in %s" % directory)
        return files
    try:
        from IPython.display import Image, display  # type: ignore
        for p in files:
            print(os.path.relpath(p, directory))
            display(Image(filename=p, width=width))
    except ImportError:
        for p in files:
            print(p)
    return files


def show_json(path, keys=None):
    if not os.path.isfile(path):
        print("Not found: %s" % path)
        return None
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(json.dumps({k: data.get(k) for k in keys} if keys and isinstance(data, dict) else data,
                     ensure_ascii=False, indent=1)[:4000])
    return data


# --------------------------------------------------------------------------- self-test
def _selftest():
    results = []

    def check(name, cond, note=""):
        results.append(bool(cond))
        print("%s: %s%s" % ("PASS" if cond else "FAIL", name, (" - " + note) if note else ""))

    tmp = tempfile.mkdtemp(prefix="axiom_selftest_")
    try:
        f = os.path.join(tmp, "out", "stage_a", "a.bin")
        os.makedirs(os.path.dirname(f))
        with open(f, "wb") as fh:
            fh.write(b"abc")
        check("sha256_file known vector",
              sha256_file(f) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        out = os.path.join(tmp, "out")
        rec = record_artifact(out, f, "stage_a")
        check("record_artifact fields", rec["bytes"] == 3 and rec["path"] == "stage_a/a.bin"
              and rec["stage"] == "stage_a" and "timestamp" in rec and "blender_version" in rec)
        check("manifest written", os.path.isfile(manifest_path(out)))
        recs = record_dir(out, "stage_a", "stage_a")
        check("record_dir skips unchanged", len(recs) == 0)
        check("verify_manifest ok", verify_manifest(out)["ok"] == 1)
        with open(f, "wb") as fh:
            fh.write(b"abcd")
        check("verify_manifest detects change", verify_manifest(out)["changed"] == 1)
        os.remove(f)
        check("verify_manifest detects missing", verify_manifest(out)["missing"] == 1)

        buf = io.StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            r = run_stage("build", out_dir=out, repo=os.path.join(tmp, "norepo"))
        finally:
            sys.stdout = old
        line = "STAGE NOT IMPLEMENTED YET: build (blender/scripts/build_model.py)"
        check("run_stage missing script", r["status"] == "not_implemented" and line in buf.getvalue())

        rb = run_blender("x.py", [], blender=os.path.join(tmp, "no_blender"), log_path=os.path.join(tmp, "l.log"))
        check("run_blender reports missing binary", rb["exit_code"] is None and rb["error"])

        hw = hardware_report()
        check("hardware_report", isinstance(hw, dict) and hw["cpu_cores"])

        # zip route: nested top folder, as GitHub 'Download ZIP' makes it
        zp = os.path.join(tmp, "AXIOM-01-main.zip")
        with zipfile.ZipFile(zp, "w") as z:
            z.writestr("AXIOM-01-main/colab/scripts/axiom_colab.py", "# stub\n")
        dest = os.path.join(tmp, "AXIOM-01")
        _extract_repo_zip(zp, dest)
        check("zip extract (nested folder)", _repo_ready(dest))
        check("ensure_repo uses existing folder", ensure_repo(repo_dir=dest) == dest)

        check("ensure_out_dir fallback", ensure_out_dir(drive_root=os.path.join(tmp, "nodrive"),
                                                        fallback=os.path.join(tmp, "fb")) == os.path.join(tmp, "fb"))
        check("scrub hides token", "SECRET" not in _scrub("a SECRET b", ["SECRET"]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ok = all(results)
    print("SELFTEST %s (%d/%d)" % ("PASS" if ok else "FAIL", sum(results), len(results)))
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    sys.exit(_selftest())
