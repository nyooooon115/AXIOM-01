# GPT・Codex 指示書（技術開発・ブランド・UI/HUD・Unity 統合）

読む順: `AGENTS.md` → この文書 → `documentation/MASTER_SPEC.md` の該当節 → 自分のタスク（`orchestrator/tasks.json` の `owner: gpt`）。

## 担当と出力
| 分野 | 要件 | 出力先 | 検証 |
|---|---|---|---|
| ブランド（ロゴ・製造番号・刻印・警告ラベル・パッケージ・マニュアル意匠） | S-10, S-17 | `design/brand/` | 実在のマークに似ていないことの確認メモ、フォントのライセンス |
| UI・HUD（レティクル・ゲージ・ディスプレイ・メニューアイコン・書体） | S-14, S-20 | `design/hud/` | 対象外機能が入っていないこと |
| Blender Python の自動化・自動検証 | S-25 | `blender/scripts/`、`validation/` | JSON の `verdict`、ローカルと Colab の両方で動くこと |
| カスタムシェーダー（熱・ホログラム・陽炎・閃光軽減） | S-16 | `shaders/` | オフラインコンパイルの結果 |
| Unity Editor ツール「AXIOM-01 Setup Manager」 | S-21 | `unity/Editor/` | `%TEMP%` の試験プロジェクトでのコンパイルと動作 |
| Animator・Expression Menu・Parameters・同期最適化 | S-15, S-20, S-22 | `unity/` | 同期 bit 数の集計（64 bit 目標）、ジェスチャー競合の確認 |
| 最終レビュー（技術品質・シェーダー・コード・Animator・最適化・自動検証） | S-29 | `reviews/final_gpt.md` | 重要度 Critical / High / Medium / Low |

## 依頼の受け方（この PC での実測済み方法）
- Claude が `codex exec` で依頼文（`prompts/dispatch/*.md`）を渡す。読み取り専用の依頼は標準出力だけで答える。
- 書き込みを伴う依頼は、Claude が用意した別フォルダ（`codex/<タスク>` ブランチ）で作業し、`reviews/handoff_codex_<タスク>.md` を残す。
- Codex Cloud で作業する場合は GitHub の非公開リポジトリを使う（接続の権限付与はユーザーが行う）。クラウドでは Blender・Unity を動かせない前提で、動かしていない検証は「未検証」と書く。

## 技術上の前提（実測）
Blender 5.3.0（Python 3.13）／Unity 2022.3.22f1／VRChat SDK 3.10.5／Modular Avatar 1.18.7／NDMF 1.14.8／lilToon 2.3.4。Built-in RP。アバターに任意のランタイム C# は不可。

## 禁止
有料 API・有料素材／API キーの記録／未実行の検証を成功と書く／`documentation/MASTER_SPEC.md`・`orchestrator/`・`.claude/`・`.agents/`・`.blend` の編集／実用兵器・弾道・実用照準・人物検知に関する実装。
