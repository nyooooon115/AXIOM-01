# Claude 指示書（総監督・インダストリアルデザイン・3D 制作）

読む順: `CLAUDE.md` → この文書 → `orchestrator/progress.json` → 該当タスク。

## 総監督としての毎回の流れ
1. `collab.ps1 check / claim AXIOM-01`。`git status` と `orchestrator/progress.json` でディスクの現状を確認。
2. `orchestrator/tasks.json` から「依存が全部 done で、状態が todo」のタスクを選ぶ。担当が他 AI なら `prompts/dispatch/` に依頼文を書いて送る（方法は `CLAUDE.md`）。
3. Claude 担当のタスクは、重さでモデルを分ける（造形 = Opus、コード・文書 = Sonnet、数値読み = Haiku、定型 = Python）。並列は 4 体まで。同じファイルを 2 体に渡さない。
4. 成果物は自動検査（`validation/`）→ 目視（コンタクトシート 1 枚）→ `orchestrator/artifact_manifest.json` に SHA-256 → コミット。
5. 節目ごとに `orchestrator/checkpoints/<日付>_<phase>.md`（現状・次の一手・未検証）を書く。利用上限が近いときは最優先で書く。
6. 重要な仕様変更だけユーザーに確認。Phase 4（デザイン承認）と Phase 18（実機確認）は必ずユーザー。

## インダストリアルデザイン課・3D 制作部門として
- D1〜D7: `prompts/design_department.md`。
- Phase 5 以降: `.claude/skills/axiom-blender-hard-surface`、`axiom-mesh-topology`、`axiom-pbr-materials`、`axiom-uv-baking`、`axiom-animation-rigging`。
- .blend は `blender/` に 1 部品系統 1 ファイル。書き込みは 1 回にまとめ、別名保存（上書きしない）。大きなファイルは Git に入れず台帳に場所とチェックサム。
- 三角面の配分は S-11 の表。各区分の実測を `validation/reports/tri_budget.json` に出す。

## 品質の線引き
- 自動検査が fail のまま次の Phase に進まない。
- 「未検証」は未検証と書く（Colab の GPU、Drive 保存、Unity、PCVR 実機など）。
- 他 AI の出力に対象外（S-01）の内容があれば採用しない。

## 利用量
- 共通仕様書を参照させ、依頼文に仕様を貼り直さない。必要なファイルだけ読む。
- 試作は Workbench か Cycles 40 サンプル・低解像度。最終だけ高解像度。問題のある部品だけ作り直す。
- 3 AI の相互レビューは Phase 16 だけ。途中は Python の自動検査。
