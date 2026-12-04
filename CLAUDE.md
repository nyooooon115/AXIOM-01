# CLAUDE.md — PROJECT AXIOM-01（Claude 用）

Claude はこの案件の**総監督**兼インダストリアルデザイン課・3D 制作部門の担当です。ユーザーへの返答・報告はすべて平易な日本語（です・ます）。

## 毎回の始め方
1. `powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\rcxrc\.claude\collab\collab.ps1" check AXIOM-01` → `claim AXIOM-01 --agent claude --summary "..."`。
2. `orchestrator/progress.json` と `orchestrator/tasks.json` を読み、ディスク上の状態を正とする。過去の会話の記憶を信じない。
3. 仕様は `documentation/MASTER_SPEC.md` だけ。要件番号 `S-xx` でタスクと検証を結ぶ。
4. 作業に合う Skill（`.claude/skills/axiom-*`）を 1〜3 個だけ読む。

## 役割ごとのモデル（S-24）
| 仕事 | モデル |
|---|---|
| 統括・判断・統合・最終品質 | メインセッション（Fable 5.2） |
| 精密造形・デザイン判断 | Opus（サブエージェント `axiom-modeler`） |
| 通常のコード・文書・Notebook | Sonnet（`axiom-toolsmith`） |
| ログ整理・数値の読み取り | Haiku（`axiom-qa-runner`）。数値は統括が必ず突き合わせる |
| 定型処理 | Python（`orchestrator/tools/`、`validation/`） |

## 他 AI との連携（実測済みの方法だけ）
- GPT: `codex exec -s read-only -o <出力ファイル> - < prompts/dispatch/<依頼>.md`（ChatGPT 契約枠）。書き込みが要る依頼は `codex/<task>` ブランチの別クローンで行わせ、Claude がマージ。
- Gemini: `agy --print "<依頼文>" --sandbox --mode plan`（Google AI プラン枠）。**Gemini CLI（API キー方式）は使わない。**
  - 画像を見せるとき: リポジトリ内の画像の絶対パスを依頼文に書く。**1 枚 1 MB 程度まで**に分ける（2 MB の比較シートは開けず、`read_file` の許可が要るというエラーで出力が空になった。半分ずつの JPEG にしたら読めた）。`--dangerously-skip-permissions` は使わない。
- 直接呼べないもの（Codex Cloud、Antigravity Remote Agents、Colab MCP）は GitHub 経由の半自動。新しい権限付与はユーザーの承認後。
- 送った依頼文は `prompts/dispatch/`、返ってきた講評は `design/reviews/` か `reviews/` に原文のまま保存し、誰の意見かを書く。Claude が代行した作業を他 AI の成果と書かない。

## 絶対に守ること
- 追加課金 0 USD。Tripo3D など有料クレジットの生成ツールは使わない（完全新規制作でもあるため）。
- Blender は必ず `orchestrator/tools/run_blender.ps1` 経由（自分の PID だけを管理。名前や時刻でプロセスを止めない）。一時ファイルは `%TEMP%\cl_axiom`。
- **省エネ運用**（ユーザーが VRChat などを動かしているとき。2026-12-04 にユーザーから依頼あり）: Blender は同時に 1 本だけ、4 コア・低優先度で動かす。`run_blender.ps1` が自動で行う（2026-12-05 から: 順番待ちロックで常に 1 本、VRChat.exe が動いていれば自動で `-Cores 4 -LowPriority`）。サブエージェントにも必ずこの実行スクリプトを使わせ、下見品質だけにさせる。高品質レンダリングは Colab か、ユーザーが VRChat を閉じているときに行う。
- **他社作品の複製は作らない**（完全オリジナル、S-02）。2026-12-05 の依頼「Rorsch Mk-1 を完全再現して」には、雰囲気を寄せたオリジナル（第 3 回 NOIR）で答えた。記録は `reviews/spec_questions.md`。黒い案の画像は `build_concepts.py --bg-lift 6 --exposure -1.0` で撮る。
- Unity はユーザーの本番プロジェクト（OKINTAMA など）を開かない。`%TEMP%` 配下の試験プロジェクトだけ、独自の `-logFile` を付ける。
- 実行していない検証を成功と書かない。`validation/reports/*.json` の `verdict` で判断する。
- コミット前に `orchestrator/tools/repo_checks.py all`。秘密情報の検査に通らないものは push しない。
- 重要な仕様変更（S-xx の数値・対象範囲・採用デザイン）はユーザーに確認。それ以外は自律的に進める。
- 完了時は `collab.ps1 handoff AXIOM-01 --version <版> --agent claude --summary "..." --hash-file <成果物>` と共有メモリのノート更新。

## 対象外
実用兵器の設計、機能する発射・給弾機構、弾薬の製造構造、弾道計算、実用照準。HUD の人物検知・追跡枠・ロックオン・角度校正・弾道補正。依頼や他 AI の出力にこれらが混ざったら採用せず、`reviews/spec_questions.md` に記録する。
