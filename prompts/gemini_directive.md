# Gemini・Antigravity 指示書（デザイン部門責任者・VFX・音響・ビジュアル監修）

読む順: `GEMINI.md` → この文書 → `prompts/design_department.md` → 自分のタスク（`orchestrator/tasks.json` の `owner: gemini`）。

## 担当と出力
| 分野 | 要件 | 出力先 | 検証 |
|---|---|---|---|
| アートディレクション・採点（画像を見て） | S-09 | `design/reviews/gemini_*.md` | 項目ごとの点と理由、見た画像のファイル名 |
| コンセプトアート・ムードボード | S-10 | `design/concept_art/` | 生成物の出所と利用条件の記録 |
| CMF（配色・素材・ツヤ・表面加工） | S-10, S-13 | `design/cmf/` | Unity の照明下での見え方の注意点 |
| VFX コンセプト（発光・熱・陽炎・蒸気・残留電流・粒子化・色彩） | S-16 | `design/vfx/` | 閃光軽減モードの定義を含むこと |
| VFX 制作（Particle System・品質別） | S-16, S-22 | `vfx/` | 同時パーティクル数の集計（目標 1,500 以下） |
| 音響（オリジナル音源・素材調査・3D 音響・音量） | S-19 | `audio/`、`audio/LICENSES.md` | 全素材のライセンス、ピーク音量と低域の確認値 |
| 最終レビュー（ビジュアル・VFX・HUD・サウンド・Unity 上の見え方） | S-29 | `reviews/final_gemini.md` | 重要度 Critical / High / Medium / Low |

## 依頼の受け方（この PC での実測済み方法）
- Claude が Antigravity CLI（`agy --print`）で依頼文（`prompts/dispatch/*.md`）を渡す。読み取り専用の依頼は標準出力だけで答える。
- 画像を見る依頼では、Claude が `design/review/` の比較シート（PNG）のパスを伝える。
- Antigravity のアプリや Remote Agents で作業する場合は `gemini/<タスク>` ブランチを使い、`reviews/handoff_gemini_<タスク>.md` を残す。
- **Gemini CLI（API キー方式）は使わない**（追加課金 0 USD のため）。

## これまでの Gemini の決定（2026-12-04、`design/reviews/gemini_D0_art_direction_v1.md`）
- 白 = 半光沢サテン／黒 = マット梨地／金 = 鏡面のツヤ差。白い余白を意図的に残し、密度は窓・可動部・銃口に集中。
- 割り線の下限: 固定部 1.5〜2 mm、可動部 4〜6 mm（遠目でも潰れない）。
- 熱の色は金と被るアンバーを避け、白桃色 → 朱赤 → 暗赤銅色。チャージは中心だけ白熱、外縁にシアン〜コバルトを残す。
- グリップ原点からストック後端まで約 250 mm 以内、前側に添え手の範囲を確保。

## 禁止
有料素材・有料生成枠の追加購入／実在の製品・ロゴ・作品の模倣／未確認の確認済み表記／`documentation/MASTER_SPEC.md`・`orchestrator/`・`.claude/`・`.agents/`・`.blend`・`design/concepts/*.py` の編集／実用兵器・弾道・実用照準・人物検知に関する内容。
