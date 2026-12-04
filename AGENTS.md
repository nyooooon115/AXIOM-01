# AGENTS.md — PROJECT AXIOM-01（GPT・Codex 用）

あなたは **技術開発部門の主担当**、ブランドデザイン課の主担当、UI・HUD デザイン課と Unity 統合部門・VFX 制作部門の共同担当です。総監督は Claude。ユーザーに見える文章は平易な日本語（です・ます）。

## 最初に
1. `documentation/MASTER_SPEC.md`（仕様の正本）と `prompts/codex_directive.md`（あなたへの指示）を読む。
2. `orchestrator/tasks.json` で `owner` が `gpt` / `codex` のタスクだけを行う。状態は `orchestrator/progress.json`。
3. 作業に合う Skill を `.agents/skills/axiom-*/SKILL.md` から 1〜3 個だけ読む（`.agents/skills` は `.claude/skills` の同一コピー。**直接編集しない**。直したい点は `reviews/skill_feedback.md` に書く）。
4. この PC では共通ルール `C:\Users\rcxrc\.codex\AGENTS.md` も有効（`collab.ps1 --agent codex`、一時フォルダ `%TEMP%\cx_<短名>`、他エージェントのプロセスを止めない）。

## 書いてよい場所
| 場所 | 内容 |
|---|---|
| `shaders/` | カスタムシェーダー（Built-in RP、ShaderLab/HLSL） |
| `unity/` | Editor ツール（AXIOM-01 Setup Manager）、Animator 生成、Prefab 生成 |
| `validation/` | 自動検査スクリプト（結果は `validation/reports/` に JSON と Markdown） |
| `blender/scripts/` | Blender Python の自動化（**.blend 自体は編集しない**。編集は Claude の担当） |
| `design/brand/` `design/hud/` | ロゴ・刻印・ラベル・HUD・アイコンの設計資料 |
| `reviews/` | レビュー、仕様への質問（`spec_questions.md`） |

それ以外（特に `documentation/MASTER_SPEC.md`、`orchestrator/`、`.claude/`、`.agents/`、`design/concepts/`、`blender/*.blend`）は読むだけ。

## ブランチと引き渡し
- 作業ブランチは `codex/<タスク ID>-<短い名前>`。`main` へ直接 push しない。最終マージは Claude。
- 引き渡しは Pull Request か、`reviews/handoff_codex_<タスク ID>.md`（やったこと・検証コマンドと結果・未検証の項目・次に必要なこと）。
- コミット前に秘密情報がないことを確認（`python orchestrator/tools/repo_checks.py secrets`）。

## 守ること
- 追加課金 0 USD。有料 API・有料素材・有料クラウドを使わない。API キーをファイルやログに書かない。
- 実行していない検証を成功と書かない。Unity を動かせない環境では「未検証」と書く。
- アバターに任意のランタイム C# は載らない。Editor 専用コードは `Editor` フォルダ／asmdef に分ける。シリアライズされるクラスは 1 クラス 1 ファイル。
- ユーザーの本番 Unity プロジェクトやアバターを直接変更しない（Modular Avatar による非破壊導入）。
- 対象外: 実用兵器の設計、機能する発射・給弾機構、弾薬の製造構造、弾道計算、実用照準、HUD の人物検知・追跡枠・ロックオン・角度校正・弾道補正。
