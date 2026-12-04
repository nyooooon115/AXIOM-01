# -*- coding: utf-8 -*-
"""Generate the 10 AXIOM-01 Colab notebooks (deterministic, nbformat 4.5, empty outputs).

Run:  python colab/scripts/make_notebooks.py
Writes colab/<name>.ipynb. No third-party modules needed (JSON is written directly).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
COLAB_DIR = os.path.dirname(HERE)

NOTEBOOKS = ["setup", "benchmark", "design_preview", "build", "materials",
             "bake", "render", "validate", "export", "resume"]

COMMON_DISCONNECT = (
    "**接続が切れたときは**: 「ランタイム > すべてのセルを実行」ではなく、このノートブックを上から順に"
    "もう一度実行してください。最初の「準備」セルが Blender・リポジトリ・保存先を自動で復元します。"
    "リポジトリが見つからないと表示されたら、先に `setup.ipynb` を実行してください。"
)

BOOTSTRAP = '''# 準備: スクリプトの場所を Python に教えます（何度実行しても同じ結果です）
import os, sys
REPO_DIR = "/content/AXIOM-01"
SCRIPTS = REPO_DIR + "/colab/scripts"
if not os.path.isfile(SCRIPTS + "/axiom_colab.py"):
    raise RuntimeError(
        "リポジトリ /content/AXIOM-01 がまだありません。"
        "先に setup.ipynb の「リポジトリ取得」セルを実行するか、"
        "左のフォルダ画面から AXIOM-01.zip を /content にアップロードしてください。")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
import axiom_colab as ax
print("axiom_colab を読み込みました。Colab 上:", ax.in_colab())'''

DRIVE_CELL = '''# 任意: Google Drive をつなぐ（出力を切断後も残したいとき）
# 実行するとダイアログが出ます。内容を確認して、ご自身で「許可」を押してください。
# つながなくても動きますが、その場合の出力は切断で消えます。
ax.mount_drive()'''

SESSION_CELL = '''# セッション復元: Blender 5.3.0 / リポジトリ / 保存先をそろえます（あれば何もしません）
S = ax.ensure_session()
OUT = S["out_dir"]
print("保存先:", OUT)
print("GPU:", "あり" if S["gpu"] else "なし（CPU・低解像度で動きます）")'''


def stage_cell(stage, note=""):
    return ('# %s ステージを実行します（スクリプト本体はリポジトリ内にあります）\n'
            'R = ax.run_stage("%s", out_dir=OUT, repo=S["repo"])\n'
            'print("結果:", R["status"])\n'
            'if R["status"] == "not_implemented":\n'
            '    print("このステージのスクリプトはまだ用意されていません。実行されていません。")%s'
            % (stage, stage, note))


def save_cell(stage):
    return ('# 保存とチェックサム: 出力ファイルの SHA-256 を manifest_colab.json に記録します\n'
            'recs = ax.record_dir(OUT, "%s", "%s")\n'
            'print("manifest:", ax.manifest_path(OUT))' % (stage, stage))


def log_cell():
    return ('# ログの最後の部分を表示します\n'
            'print(R.get("log_tail") or "(ログなし)")')


def files_cell(stage):
    return ('# 出力フォルダの中身\n'
            'for p in ax.list_files(OUT + "/%s"):\n'
            '    print(p)' % stage)


def images_cell(stage, limit=12):
    return ('# 画像を表示します\n'
            'ax.show_images(OUT + "/%s", limit=%d)' % (stage, limit))


def common_head(title, what, click, appears, extra=""):
    return ("# %s\n\n**このノートブックですること**: %s\n\n**押すもの**: %s\n\n**表示されるもの**: %s\n\n%s%s"
            % (title, what, click, appears, extra + "\n\n" if extra else "", COMMON_DISCONNECT))


def stage_nb(name, title, what, appears, stage, result_cells, extra=""):
    cells = [
        ("md", common_head(title, what,
                           "上のセルから順に、左の再生ボタン（▶）を押します。または「ランタイム > すべてのセルを実行」。",
                           appears, extra)),
        ("md", "## 1. 準備\nスクリプトの場所を登録します。"),
        ("code", BOOTSTRAP),
        ("md", "## 2. Google Drive（任意）\nつなぐと出力が Drive に残ります。許可のダイアログはご自身で操作してください。"),
        ("code", DRIVE_CELL),
        ("md", "## 3. セッション復元\nBlender 5.3.0・リポジトリ・保存先を確認し、足りなければ用意します（初回は数分かかります）。"),
        ("code", SESSION_CELL),
        ("md", "## 4. 実行\n`%s` の処理を行います。" % stage),
        ("code", stage_cell(stage)),
        ("md", "## 5. 結果の確認"),
    ]
    for c in result_cells:
        cells.append(("code", c))
    cells += [("md", "## 6. 保存とチェックサム\nファイルごとの SHA-256 を記録します。Git 側の記録（artifact_manifest.json）は後で総監督が更新するので、ここでは触りません。"),
              ("code", save_cell(stage))]
    return cells


def build_all():
    nbs = {}

    # ---- setup
    fetch = '''# リポジトリ取得（初回だけ・または切断後に /content が空になったとき）
# 方法の優先順: (a) 既に /content/AXIOM-01 がある -> 何もしない
#               (b) zip を /content に置く、または下のダイアログで選ぶ
#               (c) Colab のシークレット GITHUB_TOKEN で clone（トークンは表示・保存されません）
# 注意: トークンは画面にも出力にも残りません。シークレット欄に登録し、ノートブックからのアクセスを許可してください。
import os, glob, zipfile, shutil, tempfile, subprocess, base64
AXIOM_REPO = "nyooooon115/AXIOM-01"
REPO_DIR = "/content/AXIOM-01"
MARK = "colab/scripts/axiom_colab.py"

def _ready():
    return os.path.isfile(os.path.join(REPO_DIR, MARK))

def _unzip(zp):
    tmp = tempfile.mkdtemp(prefix="axiom_unzip_", dir="/content")
    with zipfile.ZipFile(zp) as z:
        base = os.path.realpath(tmp)
        for n in z.namelist():
            t = os.path.realpath(os.path.join(tmp, n))
            if not (t == base or t.startswith(base + os.sep)):
                raise RuntimeError("zip に不正なパスがあります: " + n)
        z.extractall(tmp)
    root = next((c for c in [tmp] + [os.path.join(tmp, d) for d in sorted(os.listdir(tmp))]
                 if os.path.isfile(os.path.join(c, MARK))), None)
    if root is None:
        raise RuntimeError("zip の中に " + MARK + " が見つかりません")
    if os.path.isdir(REPO_DIR):
        shutil.rmtree(REPO_DIR)
    shutil.move(root, REPO_DIR)
    shutil.rmtree(tmp, ignore_errors=True)

if _ready():
    print("リポジトリは既にあります:", REPO_DIR)
else:
    for zp in sorted(glob.glob("/content/AXIOM*.zip") + glob.glob("/content/axiom*.zip")):
        try:
            _unzip(zp); print("zip から展開しました:", zp); break
        except Exception as e:
            print("zip を使えませんでした:", zp, e)
    if not _ready():
        try:
            from google.colab import userdata
            _tok = userdata.get("GITHUB_TOKEN")
        except Exception:
            _tok = None
        if _tok:
            _hdr = "Authorization: Basic " + base64.b64encode(("x-access-token:" + _tok).encode()).decode()
            _env = dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraheader",
                        GIT_CONFIG_VALUE_0=_hdr, GIT_TERMINAL_PROMPT="0")
            _url = "https://github.com/" + AXIOM_REPO + ".git"
            _p = subprocess.run(["git", "clone", "--depth", "1", _url, REPO_DIR], env=_env,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            subprocess.run(["git", "-C", REPO_DIR, "remote", "set-url", "origin", _url])
            _msg = _p.stdout.decode("utf-8", "replace").replace(_tok, "***").replace(_hdr, "***")
            print(_msg[-500:])
            _tok = _hdr = _env = None
        else:
            print("シークレット GITHUB_TOKEN が見つかりません。zip をアップロードします。")
    if not _ready():
        from google.colab import files
        os.chdir("/content")
        for _n in files.upload():
            if _n.lower().endswith(".zip"):
                _unzip("/content/" + _n); break
    print("取得結果:", "成功" if _ready() else "失敗（zip を /content に置いてからもう一度実行してください）")'''

    hw = '''# このマシンの性能を表示します
import json
print(json.dumps(ax.hardware_report(), ensure_ascii=False, indent=1))'''
    hw_save = '''# 性能レポートを保存して記録します
import json, os
os.makedirs(OUT + "/setup", exist_ok=True)
with open(OUT + "/setup/hardware_report.json", "w", encoding="utf-8") as f:
    json.dump(ax.hardware_report(), f, ensure_ascii=False, indent=1)
ax.record_dir(OUT, "setup", "setup")'''
    nbs["setup"] = [
        ("md", common_head("AXIOM-01 セットアップ", "Colab を AXIOM-01 の制作用に整えます（リポジトリ取得・Blender 5.3.0 導入・保存先の用意・性能の確認）。",
                           "上のセルから順に、再生ボタン（▶）を押します。Drive の許可ダイアログだけはご自身で確認して押してください。",
                           "取得の結果、Blender のバージョン、保存先、CPU・メモリ・GPU の一覧。",
                           "このリポジトリは非公開です。zip をアップロードするか、Colab のシークレットに `GITHUB_TOKEN` を登録してください。")),
        ("md", "## 1. リポジトリ取得\nzip（`AXIOM-01.zip`）か、シークレット `GITHUB_TOKEN` のどちらかを使います。"),
        ("code", fetch),
        ("md", "## 2. 準備\nスクリプトの場所を登録します。"),
        ("code", BOOTSTRAP),
        ("md", "## 3. Google Drive をつなぐ（任意・おすすめ）\nこのセルを実行するとダイアログが出ます。内容を確認し、ご自身で許可してください。"
               "つながないと、出力はセッションを閉じると消えます。"),
        ("code", DRIVE_CELL),
        ("md", "## 4. Blender 5.3.0 などの用意\n"
               "Blender は 5.3.0 に固定しています。ヘッドレス動作に必要な apt パッケージ"
               "（libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1 libsm6 libxkbcommon0）を入れます。"
               "**この一覧が正確かどうかは、最初の実機実行で確認します（まだ確認していません）。** 初回は約 390 MB のダウンロードがあります。"),
        ("code", SESSION_CELL),
        ("md", "## 5. 性能の確認"),
        ("code", hw),
        ("md", "## 6. 保存とチェックサム"),
        ("code", hw_save),
    ]

    # ---- benchmark
    bench_show = '''# ベンチマーク結果（主な項目だけ）
d = ax.show_json(OUT + "/benchmark/bench_colab.json", keys=["label", "blender_version", "cpu_count", "tests"])
ax.show_images(OUT + "/benchmark", limit=6, width=420)'''
    nbs["benchmark"] = stage_nb(
        "benchmark", "AXIOM-01 ベンチマーク",
        "この環境で Blender・レンダリング・FBX 書き出しが動くか、速さを測ります。GPU が無ければ自動で CPU・低解像度になります。",
        "測定結果の JSON と、小さなテスト画像。",
        "benchmark", [log_cell(), bench_show])

    nbs["design_preview"] = stage_nb(
        "design_preview", "AXIOM-01 デザインプレビュー",
        "全コンセプト案を低解像度でレンダリングし、見た目を確認するための画像（hero と side）を作ります。",
        "コンセプトごとの小さな画像。",
        "design_preview", [log_cell(), images_cell("design_preview", 16)])

    nbs["build"] = stage_nb(
        "build", "AXIOM-01 モデル生成",
        "Blender のスクリプトで本体モデル（.blend）を作ります。",
        "実行ログの最後の部分と、出力ファイルの一覧。",
        "build", [log_cell(), files_cell("build")])

    nbs["materials"] = stage_nb(
        "materials", "AXIOM-01 マテリアル",
        "build の結果にマテリアル（金属・セラミックなど）を設定します。先に build.ipynb を実行してください。",
        "実行ログの最後の部分と、出力ファイルの一覧。",
        "materials", [log_cell(), files_cell("materials")])

    nbs["bake"] = stage_nb(
        "bake", "AXIOM-01 テクスチャ・ベイク",
        "マテリアルをテクスチャ画像に焼き込みます。GPU が無いと CPU・低解像度で動きます（時間がかかることがあります）。",
        "実行ログの最後の部分と、出力ファイルの一覧、テクスチャのプレビュー。",
        "bake", [log_cell(), files_cell("bake"), images_cell("bake", 8)])

    nbs["render"] = stage_nb(
        "render", "AXIOM-01 レンダリング",
        "複数の方向から画像を作ります。GPU が無いと CPU・低解像度に自動で切り替わります。",
        "各方向の画像。",
        "render", [log_cell(), images_cell("render", 16)])

    val_show = '''# 検査レポート（JSON）の verdict を表示します
import glob, json
found = False
for p in sorted(glob.glob(OUT + "/validate/**/*.json", recursive=True)):
    found = True
    try:
        with open(p, "r", encoding="utf-8") as f:
            d = json.load(f)
        print(p, "->", d.get("verdict", "(verdict 項目なし)") if isinstance(d, dict) else "(JSON)")
    except Exception as e:
        print(p, "読み込み失敗:", e)
if not found:
    print("検査レポートはまだありません。")'''
    nbs["validate"] = stage_nb(
        "validate", "AXIOM-01 自動検査",
        "モデルを自動検査します（三角面数・法線・UV など）。結果は verdict（合格 / 不合格）で確認します。",
        "ログの最後の部分と、検査レポートの verdict。",
        "validate", [log_cell(), val_show])

    nbs["export"] = stage_nb(
        "export", "AXIOM-01 FBX 書き出し",
        "Unity に渡す FBX を書き出します。validate が合格してから実行してください。",
        "ログの最後の部分と、出力ファイルの一覧。",
        "export", [log_cell(), files_cell("export")])

    # ---- resume
    resume_verify = '''# 記録済みファイルの SHA-256 を再確認します
V = ax.verify_manifest(OUT)
print("正常 %d / 変更あり %d / 見つからない %d" % (V["ok"], V["changed"], V["missing"]))
for it in V["items"]:
    mark = {"ok": "OK  ", "changed": "変更", "missing": "なし"}[it["status"]]
    print(mark, it["stage"], it["path"])
if V["changed"] or V["missing"]:
    print("\\n変更・欠落があります。該当ステージのノートブックをもう一度実行してください。")
if not V["items"]:
    print("記録がまだありません（初めて、または Drive が未接続の可能性があります）。")'''
    resume_list = '''# manifest_colab.json の中身（新しい記録から最大 20 件）
import json, os
mp = ax.manifest_path(OUT)
if os.path.isfile(mp):
    recs = json.load(open(mp, encoding="utf-8"))["records"]
    for r in recs[-20:][::-1]:
        print(r["timestamp"], r["stage"], r["path"], r["bytes"], r["sha256"][:12])
else:
    print("manifest_colab.json はまだありません:", mp)'''
    resume_save = '''# 再確認の結果を保存して記録します
import json, os
os.makedirs(OUT + "/resume", exist_ok=True)
with open(OUT + "/resume/resume_report.json", "w", encoding="utf-8") as f:
    json.dump(V, f, ensure_ascii=False, indent=1)
ax.record_dir(OUT, "resume", "resume")'''
    nbs["resume"] = [
        ("md", common_head("AXIOM-01 再開（切断のあとに）", "切断後に作業環境（Blender・リポジトリ・保存先）を作り直し、以前の出力が無事か SHA-256 で確かめます。",
                           "上のセルから順に再生ボタン（▶）を押します。Drive の許可ダイアログはご自身で押してください。",
                           "記録済みファイルごとに「正常 / 変更 / なし」。",
                           "リポジトリが無いときは先に `setup.ipynb` の「リポジトリ取得」を実行してください。")),
        ("md", "## 1. 準備"),
        ("code", BOOTSTRAP),
        ("md", "## 2. Google Drive（任意・おすすめ）\nつながないと以前の出力は見つかりません。"),
        ("code", DRIVE_CELL),
        ("md", "## 3. セッション復元"),
        ("code", SESSION_CELL),
        ("md", "## 4. 記録の一覧"),
        ("code", resume_list),
        ("md", "## 5. SHA-256 の再確認"),
        ("code", resume_verify),
        ("md", "## 6. 保存とチェックサム"),
        ("code", resume_save),
    ]
    return nbs


def to_nb(name, cells):
    out = []
    for i, (kind, text) in enumerate(cells):
        cid = "%s-%02d" % (name.replace("_", "-"), i)
        lines = text.split("\n")
        source = [l + "\n" for l in lines[:-1]] + [lines[-1]]
        if kind == "md":
            out.append({"cell_type": "markdown", "id": cid, "metadata": {}, "source": source})
        else:
            out.append({"cell_type": "code", "id": cid, "metadata": {}, "execution_count": None,
                        "outputs": [], "source": source})
    return {
        "cells": out,
        "metadata": {
            "colab": {"name": "AXIOM-01_%s.ipynb" % name, "provenance": []},
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main():
    nbs = build_all()
    assert sorted(nbs) == sorted(NOTEBOOKS), sorted(nbs)
    for name in NOTEBOOKS:
        path = os.path.join(COLAB_DIR, name + ".ipynb")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(to_nb(name, nbs[name]), f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("wrote", path, os.path.getsize(path), "bytes")
    print("OK: %d notebooks generated" % len(NOTEBOOKS))


if __name__ == "__main__":
    main()
