---
name: axiom-auto-qa
description: Use to run or extend the S-25 automated checks and S-26 visual checks for PROJECT AXIOM-01 (JSON + Markdown, verdict, SHA-256). 自動品質検査、三角面数、チェックサム、12 方向レンダー、未検証。
---

# Automated Quality Assurance（自動品質検査）

担当部門: 品質管理部門／技術開発部門 ／ 主担当 AI: GPT・Codex（スクリプト）、Claude（レビュー） ／ 関連要件: S-25, S-26, S-11, S-22, S-31

## 使用条件
- モデル・テクスチャ・Prefab・メニューを作った／直したあと、納品物にする前。
- 設計段階の見た目の相談だけなら読まなくてよい。

## 必要な知識
- 検査は `validation/` の Python／PowerShell スクリプト。結果は **JSON と Markdown の両方**を `validation/out/` に出す。
- 各結果 JSON の必須項目: `check_id`、`target`、`target_sha256`、`value`、`limit`、`verdict`（`pass`／`fail`／`未検証`）、`run_at`、`tool_versions`。
- S-25 の 19 項目: 三角面数／オブジェクト数／Renderer 数／マテリアル数／メッシュ破損／意図しない非多様体／重複頂点／法線／UV／テクスチャ欠損／テクスチャメモリ／装飾アニメの視覚的干渉／シェーダーコンパイル／Animator／SDK 互換性／パラメーター消費／ファイル整合性／チェックサム／素材ライセンス。
- 上限（S-11, S-22）: 三角面 Ultra ≤ 600,000／High ≤ 300,000／Optimized ≤ 100,000／Lightweight ≤ 50,000、マテリアルスロット ≤ 16、Renderer ≤ 20、テクスチャメモリ ≤ 128 MB、同時パーティクル ≤ 1,500、同期 ≤ 64 bit。
- Blender で見る: 三角面数、非多様体、重複頂点、法線、UV、メッシュ破損、オブジェクト数、装飾アニメの干渉（フレーム走査）、12 方向レンダー。ツールは Blender 5.3.0 ヘッドレス（ローカル検証済みスキル blender-qa-kit の `bqa.ps1` が使える）。
- Unity で見る: Renderer 数、マテリアルスロット、テクスチャメモリ、シェーダーコンパイル、Animator、SDK 互換性、同期パラメーター、missing script。
- どちらでも: SHA-256、ライセンス台帳（`documentation/LICENSES.md`）との突合。

## 実行手順
1. 対象ファイルの SHA-256 を計算し `orchestrator/artifact_manifest.json` と照合（不一致なら即 fail）。
2. Blender 側: `validation/blender_checks.py` を `blender -b <file> -P ...` で実行 → `validation/out/blender_<対象>.json/.md`。
3. 12 方向レンダー（S-26）: `validation/render_12.py`。固定カメラで前・後・左・右・上・下と斜め 6 方向、解像度は試作 1024、最終 2048（`reviews/renders/<対象>/<版>/`）。加えて外装・内部装飾・HUD の接写、収納／展開、冷却、粒子化、品質別比較、ターンテーブル。
4. Unity 側: 一時プロジェクトで `validation/unity_batch.ps1` → `validation/out/unity_<対象>.json/.md`。
5. 集約: `validation/summarize.py` が全 JSON を読み `validation/out/summary.md` を作る。1 件でも `fail` があれば全体 `fail`、`未検証` が残れば全体は `pass` にせず「一部未検証」とする。
6. 結果を `orchestrator/tasks.json` の「検証結果」欄に書き、チェックポイントを `orchestrator/checkpoints/` に保存。

## 品質基準
- 数値項目は上記の上限に対して `value ≤ limit`。非多様体（意図しないもの）0、重複頂点 0、反転法線 0、UV 外れ 0、テクスチャ欠損 0。
- すべての検査が `verdict` を持つ。空欄・欠落は fail 扱い。
- 12 方向 + 接写が実在し、画像の欠けが 0。
- **実行していない検査は必ず「未検証」と書き、pass にしない**（S-02-6）。
- 素材ライセンス: 使用素材すべてが `documentation/LICENSES.md` に記載され、商用利用・再配布可否が明記されている。

## 禁止事項
- 未実行・失敗した検査を成功と報告しない。コンセプト画像だけで完成と判断しない（S-26）。
- 実用兵器の設計検査・弾道計算などを検査項目に加えない（S-01）。
- 閾値を結果に合わせて緩めない（変更は総監督がユーザー承認つきで）。
- 追加費用 0 USD、有料 API 禁止、認証情報を出力に入れない、ユーザーの既存ファイルを上書きしない、外部サービスの新権限はユーザー承認（S-02）。
- 検査のため本番 Unity プロジェクトや原本 .blend を直接変更しない。

## 検証方法
- 検査スクリプト自体を、故意に壊した小さなテスト .blend（三角面超過・法線反転）で走らせ、`fail` が出ることを `validation/tests/` で確認。
- `validation/check_skills.py` で Skill の書式も検査する。
- 実機（VRChat 内）確認は Phase 18。実施前は「未検証」。

## 失敗時の対処
- Blender が起動しない／bpy エラー → バージョン（5.3.0）とスクリプトのパスを確認し `execution_logs/` に保存。
- レンダーが重い → CPU 低解像度（512）に落として試作確認し、最終だけ高解像度。
- JSON が壊れた → 再実行して上書きせず日時付きで保存。3 回直らなければ総監督へ。

## 参考資料
- `documentation/MASTER_SPEC.md` S-25, S-26, S-31
- `documentation/LICENSES.md`
- ローカルスキル: blender-qa-kit, blender-asset-qa, unity-vrchat-validation, vrchat-performance-budget
- 検査レポートの置き場所は常に `validation/out/`。再実行時は日時付きの新ファイルにし、古い結果を消さない。
- 結果の読み手が迷わないよう、Markdown の先頭に全体 verdict と未検証一覧を書く。
