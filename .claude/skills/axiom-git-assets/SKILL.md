---
name: axiom-git-assets
description: Use for branches, commits, .gitignore, and large-file handling (Google Drive + manifest) in PROJECT AXIOM-01. ブランチ、コミット、Drive 保存、チェックサム、.gitignore。
---

# Git and Asset Management（Git とアセット管理）

担当部門: 総監督／技術開発部門 ／ 主担当 AI: Claude（統合）、全 AI（自分のブランチ） ／ 関連要件: S-06, S-07, S-02, S-27

## 使用条件
- ブランチを切る・commit/push する・大きなファイルを保存する・成果物を記録するとき。

## 必要な知識
- リポジトリは **private**。ローカル環境: git 2.56.1、`gh` CLI ログイン済み。
- 小さなテキスト（スクリプト・JSON・Markdown・C#・シェーダー）は Git。大きなバイナリ（`.blend`、FBX、4K テクスチャ、音源、動画、`.unitypackage`、レンダー画像）は **Google Drive**。
- Drive のフォルダ: `AXIOM-01/<種別>/<版>/`（種別 = blender／fbx／textures／audio／renders／release）。
- 記録先: `orchestrator/artifact_manifest.json`。1 件の形:
  `{"id","path_drive","path_repo_pointer","version","sha256","size_bytes","task_id","created_by","created_at","license"}`。
- ファイル名は英数字とアンダースコア。版を必ず付ける（例 `axiom01_body_v0_3.blend`）。
- 単位・座標の取り決めは MASTER_SPEC 末尾（+X 前、+Z 上、メートル）。

## 実行手順
1. ブランチ名: `claude/<task>`、`codex/<task>`、`gemini/<task>`（例 `codex/validation-checks`）。`main` は Claude が統合するときだけ更新。
2. 着手: `git fetch`、`git switch -c <ai>/<task> origin/main`。`orchestrator/tasks.json` に自分のブランチを書く。
3. commit メッセージ: `<type>(<scope>): <日本語または英語の 1 行> [T-xx-nnn]`。type は feat／fix／docs／chore／asset／qa／skill。本文に変更理由と検証結果（pass／未検証）。
4. 大きなバイナリ: Drive に保存 → SHA-256 を計算（`python orchestrator/tools/hash_file.py <path>`）→ `artifact_manifest.json` に追記 → 追記だけを commit。バイナリ自体は commit しない。
5. push 前に秘密情報検査（`axiom-security-license` の手順）。通らなければ push しない。
6. PR を作り、Claude がレビューして統合。PR 本文にタスク ID、検証 JSON のパス、未検証項目を書く。
7. `.gitignore` に最低限: `*.blend` `*.blend1` `*.fbx` `*.unitypackage` `*.wav` `*.mp4` `*.psd` `Library/` `Temp/` `Logs/` `.env` `*.key` `*.pem` `credentials*` `token*` `__pycache__/` `.ipynb_checkpoints/` `validation/out/tmp/` `.claude/settings.local.json`。
8. `.agents/skills/` は `orchestrator/tools/sync_skills.py` が作る。直接編集しない。

## 品質基準
- main の履歴に 1 MB を超える単一ファイルが 0 件（例外は総監督の判断で記録）。
- `artifact_manifest.json` の全項目で `sha256` が 64 桁 16 進、Drive の実ファイルのハッシュと一致。
- すべての commit にタスク ID。ブランチ名が規則に一致。
- リポジトリが private（`gh repo view --json visibility` で `PRIVATE`）。

## 禁止事項
- **共有ブランチ（main など）への force push**、履歴書き換え。
- 秘密情報（API キー・トークン・認証ファイル・`.env`）を commit しない。誤って入れたら即ユーザーに報告し、キーの無効化を依頼（履歴だけ消して済ませない）。
- 他 AI のブランチへの直接 push、同じ .blend の同時編集（S-06）。
- 実用兵器の設計資料・機能する発射／給弾機構・弾道計算を保存・commit しない（S-01）。
- 追加費用 0 USD（有料ストレージ・有料 LFS 容量を買わない）、有料素材を入れない、検証していないものを成功と書かない、ユーザーの既存ファイルを上書きしない、リポジトリの公開や外部サービスへの新権限付与はユーザー承認（S-02）。

## 検証方法
- `python validation/check_manifest.py`: マニフェストの項目欠落、ハッシュ形式、重複 ID、サイズ 0 を検査 → `validation/out/manifest_check.json`。
- `git ls-files -s | ...` 相当で大きなファイルを検出する `validation/check_repo_size.py`（上限 1 MB、要作成）。
- Drive 実ファイルとのハッシュ照合は Drive 接続のあるセッションだけで実施。接続がなければ「未検証」。

## 失敗時の対処
- push が拒否 → fetch して rebase（自分のブランチのみ）。共有ブランチでは force しない。
- 大きいファイルを誤 commit（未 push）→ `git reset --soft` で戻し、バイナリを Drive へ。push 済みなら総監督へ。
- マニフェスト競合 → 後の人が両方の項目を残してマージ。3 回直らなければ総監督へ。

## 参考資料
- `documentation/MASTER_SPEC.md` S-06, S-07, 末尾の座標・単位
- `orchestrator/artifact_manifest.json`
- ローカルスキル: antigravity-collab, skill-maintenance
- 大きな変更の前後は、タグ `v0.x-<日時>` を付けて戻せるようにする（共有ブランチへの force は使わない）。
- マニフェストの更新は 1 件ずつ小さく commit し、競合を減らす。
