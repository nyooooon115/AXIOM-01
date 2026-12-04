# PROJECT AXIOM-01

架空メーカー **AXIOM INDUSTRIES** の、VRChat PCVR 向け完全オリジナル SF レールガン型デジタルアクセサリー（**非機能のゲーム用小道具**）を、Claude・GPT/Codex・Gemini/Antigravity の共同制作で作るリポジトリです。

- いまの段階: **Phase 3（デザイン部門）→ Phase 4（ユーザーのデザイン承認待ち）**
- 進み具合: `orchestrator/progress.json`　／　仕様の正本: `documentation/MASTER_SPEC.md`
- 追加課金: **0 USD**（`orchestrator/budget.json`）

## 最初に読むもの
| 立場 | 読む順 |
|---|---|
| ユーザー | この README → `documentation/environment_report.md` → `design/review/`（比較画像） |
| Claude | `CLAUDE.md` → `prompts/claude_directive.md` |
| GPT・Codex | `AGENTS.md` → `prompts/codex_directive.md` |
| Gemini・Antigravity | `GEMINI.md` → `prompts/gemini_directive.md` |
| デザイン部門の全員 | `prompts/design_department.md` → `design/D0_design_language.md` |

## フォルダ
| フォルダ | 中身 | 主担当 |
|---|---|---|
| `documentation/` | マスター仕様書、環境レポート、Skill の書式、ライセンス一覧 | Claude |
| `orchestrator/` | タスク・進捗・予算・成果物台帳・依存関係、チェックポイント、実行ログ、共通ツール | Claude |
| `prompts/` | 各 AI への指示書と、実際に送った依頼文（`dispatch/`） | Claude |
| `.claude/skills/` `.agents/skills/` | 専門 Skill 24 件（前者が正本、後者は同一コピー） | Claude |
| `.claude/agents/` | Claude の専門サブエージェント定義 | Claude |
| `design/` | D0〜D7 のデザイン資料、コンセプト定義（`concepts/`）、制作ツール（`tools/`）、他 AI の講評（`reviews/`）、比較画像（`review/`） | デザイン部門 |
| `blender/` `assets/` `textures/` `animations/` | 3D 本制作（Phase 5 以降） | Claude Code |
| `shaders/` `vfx/` `audio/` `unity/` | シェーダー、VFX、音、Unity 統合（Phase 9 以降） | GPT・Gemini |
| `colab/` | Colab Notebook 10 本と共通スクリプト | Claude |
| `validation/` | 自動検査スクリプトと結果（`reports/`） | 品質管理 |
| `reviews/` | 最終レビュー、仕様への質問 | 3 AI |
| `release/` | 納品物（大きなファイルは台帳に場所とチェックサムだけ記録） | Claude |

## よく使うコマンド（ローカル PC）
```powershell
# コンセプトを作ってレンダリング（Blender 5.3.0、自分の PID だけ管理する起動スクリプト経由）
powershell -NoProfile -ExecutionPolicy Bypass -File orchestrator\tools\run_blender.ps1 -Script design\tools\build_concepts.py -ScriptArgs "--concepts all --out $env:TEMP\cl_axiom\concepts --views hero,side,sil --quality draft"
```
```powershell
# リポジトリ検査（Skill 24 件の書式と同期、秘密情報の混入、台帳 JSON）
& "$env:LOCALAPPDATA\ClaudeTools\Python313\python.exe" orchestrator\tools\repo_checks.py all
```

## 決まりごと（抜粋。全文は MASTER_SPEC の S-02）
- 有料 API・追加クレジット・有料素材・有料 VM は使わない。認証情報をリポジトリに入れない。
- 実行していない検証を成功と書かない。実機確認できないものは「未検証」。
- 同じ .blend を 2 つの AI が同時に編集しない。担当フォルダとブランチを分け、最終マージは Claude。
- 実在の兵器の設計・構造・弾道・照準に関するものは作らない（内部メカは架空の装飾）。
