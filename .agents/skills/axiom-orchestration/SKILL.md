---
name: axiom-orchestration
description: Use when decomposing, assigning, tracking or handing off PROJECT AXIOM-01 tasks across Claude, GPT/Codex and Gemini/Antigravity. タスク管理、tasks.json、担当割り、引き継ぎ、最終レビュー。
---

# Multi-Agent Orchestration（複数 AI の統括）

担当部門: 総監督 ／ 主担当 AI: Claude ／ 関連要件: S-03, S-06, S-07, S-24, S-29

## 使用条件
- タスクの追加・分担・進捗更新・引き継ぎ・最終レビューを行うとき。
- 1 つの成果物を作るだけの作業者は、自分のタスク記録の更新方法だけ読めばよい。

## 必要な知識
- 管理ファイルは `orchestrator/`: `tasks.json`／`progress.json`／`budget.json`／`artifact_manifest.json`／`dependencies.json`／`checkpoints/`／`execution_logs/`。
- タスク記録の項目（S-07）: タスク ID／担当 AI／優先順位／依存関係／入力ファイル／出力ファイル／品質基準／実行状態／検証結果／Git コミット／チェックポイント。
- 実行状態の値: `todo`／`in_progress`／`blocked`／`review`／`done`。
- 担当（S-03）: 総監督 Claude／デザイン責任 Gemini／3D 制作 Claude Code／技術開発 GPT・Codex／VFX 制作 Gemini・GPT／音響 Gemini／Unity 統合 GPT・Gemini／品質管理 Claude・GPT・Gemini。
- 連携手段（ローカル検証済み）: Codex CLI 0.172.0（ChatGPT ログイン）、Antigravity CLI `agy` 1.5.10（Gemini 4 系を一覧表示）。Gemini CLI 0.68.0 は API キー認証のため **使わない**（0 USD）。実際に使えるモデルは `documentation/environment_report.md` に実測で書く。
- 指示書: `CLAUDE.md`／`AGENTS.md`／`GEMINI.md`／`prompts/*_directive.md`。

## 実行手順
1. 仕様の S-xx から作業を分解し、`orchestrator/tasks.json` に追加（ID は `T-<フェーズ>-<連番>`、例 `T-05-003`）。依存は `dependencies.json` に `{"T-05-003": ["T-04-001"]}` の形。
2. **1 ディレクトリ 1 担当、1 ブランチ 1 担当**。ブランチは `<ai>/<task>`（`axiom-git-assets` 参照）。同じ `.blend` を 2 つの AI が同時に編集しない。着手前に `tasks.json` の担当と状態を確認し、`in_progress` を自分で書く。
3. モデル使い分け（S-24）: 総監督＝高性能 Claude、精密造形＝Opus 系、通常コード＝中位、技術設計＝GPT、ビジュアル監修＝Gemini、ログ整理＝軽量、定型処理＝Python。
4. 読む量を減らす: 共通仕様書と自分のタスク記録だけ読む、差分ベース、長文出力を避ける、試作は低解像度。重複タスクは作らず `tasks.json` を先に検索。
5. 区切りごとに `orchestrator/checkpoints/<タスクID>_<日時>.json`（入力・出力・SHA-256・次の一手）を保存。ログは `execution_logs/` へ（秘密情報を含めない）。
6. 利用上限に達したら: 作業を中断し、チェックポイント＋`reviews/handoff_<日時>.md`（何を終えたか／残り／ハマった点／触ったファイル）を書いて commit → `tasks.json` を `blocked`（理由: usage limit）にして次の AI に渡す。上限を回避する手段は取らない。
7. 統合: 最終マージは Claude。他 AI のブランチは Claude がレビューし、検証が通ってから統合。
8. 完成工程でだけ最終相互レビュー（S-29）: Claude＝造形・一貫性・マテリアル、GPT＝技術・シェーダー・コード・Animator・最適化、Gemini＝ビジュアル・VFX・HUD・サウンド・Unity 上の見え方。重要度 Critical／High／Medium／Low。Critical・High が残る間は完成扱いにしない。途中の自動検査は省略しない。

## 品質基準
- すべての `tasks.json` 項目が上記 11 項目を埋めている（空欄 0）。
- `in_progress` は 1 担当・1 ディレクトリにつき 1 件。依存の循環 0。
- 完了にするタスクは出力ファイルが `artifact_manifest.json` にあり、検証結果が `pass`（または明示的な `未検証`）。
- 仕様の矛盾は `reviews/spec_questions.md` に記録されている（勝手に解釈しない）。

## 禁止事項
- 同じ .blend の同時編集、他担当ディレクトリの無断編集、`MASTER_SPEC.md` の無断変更（変更は総監督だけ、重要変更はユーザー承認）。
- 実用兵器の設計・機能する発射／給弾・弾道計算・実用照準を任務に含めない（S-01）。
- 追加費用 0 USD。有料 API・追加クレジット・Google Cloud 有料 VM を使わない。利用上限・認証制限を回避しない。Gemini CLI（API キー認証）を使わない。新しい外部権限はユーザー承認。秘密情報をログ・成果物に入れない（S-02）。
- 実行していない作業を `done` にしない。

## 検証方法
- `orchestrator/tools/check_tasks.py`（要作成）で 11 項目の欠落・循環依存・二重担当を検査 → `validation/out/tasks_check.json`。
- `progress.json` の完了率が `tasks.json` から再計算した値と一致。
- `budget.json` の追加支出が 0 USD であること（`axiom-security-license` 参照）。

## 失敗時の対処
- 衝突（二重担当）→ 後から着手した側が中止し `blocked` に。ブランチを分け直す。
- 他 AI が応答しない → 引き継ぎ記録から Claude が作業を引き取る。
- 3 回直らなければ総監督（Claude）、総監督で解決しなければユーザーへ。

## 参考資料
- `documentation/MASTER_SPEC.md` S-03, S-06, S-07, S-24, S-29
- Codex Skills 公式ドキュメント（Codex 側は `.agents/skills`）
- Antigravity Skills: https://antigravity.google/docs/skills
- ローカルスキル: antigravity-collab, production-router, skill-maintenance
- 引き継ぎ記録は読み手が最初の 5 分で再開できる量（1 画面分）にまとめる。
- 優先順位は P0（ブロッカー）／P1／P2 の 3 段階で `tasks.json` に書く。
