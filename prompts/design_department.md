# デザイン部門 指示書（責任者: Gemini／参加: Claude・GPT）

仕様の正本は `documentation/MASTER_SPEC.md`（S-09・S-10・S-14・S-16）。デザイン言語は `design/D0_design_language.md`。

## 課と担当
| 課 | 主担当 | 出力先 |
|---|---|---|
| コンセプトアート | Gemini | `design/concept_art/`、`design/reviews/` |
| インダストリアルデザイン | Claude | `design/concepts/*.py`（立体試作の定義）、`design/review/`（比較画像） |
| UI・HUD | GPT・Gemini | `design/hud/` |
| CMF | Gemini・Claude | `design/cmf/` |
| ブランド | GPT | `design/brand/` |
| VFX コンセプト | Gemini | `design/vfx/` |

## 工程と合否
| 工程 | 内容 | 出力 | 状態（2026-12-04） |
|---|---|---|---|
| D0 | 世界観・ブランド・デザイン言語 | `design/D0_design_language.md` | v1.2（Gemini の講評と、ユーザーの「流線形・Rorsch Mk-1 のようなフォルム」を反映） |
| D1 第 1 回 | 12 種類のコンセプト（色違い不可） | `design/concepts/c01..c12_*.py`、`design/review/round1/` | 完了。ユーザーの方向づけ前の案として保管 |
| D1 第 2 回 | 流線形の 12 案（D0 9 章、調査 `design/research/R1_*.md`） | `design/concepts_r2/s01..s12_*.py`、`design/review/AXIOM01_R2_*.png` | 完了（12 案とも build ok） |
| D2 | 採点して 3 案へ | `design/D2_selection.md`、`design/concepts_r2/scores.json`、`design/review/AXIOM01_R2_top3.png` | 完了。Claude と Gemini が画像を見て採点。最終 3 案 = S05・S01・S08（最高 76.0 点） |
| D1 第 3 回 | NOIR の 12 案（D0 10 章、方針 `design/research/R2_noir_direction.md`）。ユーザーの「Rorsch Mk-1 を完全再現して」への回答（複製はせず、雰囲気を寄せたオリジナル） | `design/concepts_r3/n01..n12_*.py`、`design/review/AXIOM01_R3_*.png` | 完了（12 案とも build ok） |
| D2（第 3 回） | 採点して 3 案へ | `design/D2b_selection_r3.md`、`design/concepts_r3/scores.json`、`design/review/AXIOM01_R3_top3.png` | 完了。Claude と Gemini が画像を見て採点。最終 3 案 = N01・N05・N06（最高 78.5 点） |
| D3 | **ユーザーの承認** | 採用案の ID を `orchestrator/progress.json` に記録 | 2026-12-05 に第 3 回の比較シートを提示（第 2 回の 3 案も選べる）。回答待ち |
| D4 | 採用案の外観資料・配色・素材・刻印・HUD・VFX | `design/D4_*` | 承認後 |
| D5 | Blender の低密度立体試作 | `blender/blockout/` | 承認後 |
| D6 | 12 方向レンダリングで確認・修正 | `design/review/D6_*` | |
| D7 | デザイン固定、3D 制作部門へ引き渡し | `design/D7_design_freeze.md` | |

## 採点（S-09）
シルエット 20／オリジナリティ 15／高級感 15／装飾造形 15／変形演出 10／VFX との一貫性 10／アバターとのバランス 10／ブランドの一貫性 5。目標 85 点以上。
- **画像と立体試作を見て採点する。** 文章だけの採点は「暫定」と明記する。
- 採点者ごとに `design/reviews/<ai>_scores_<版>.md` を残す。総監督の集計は `design/concepts/scores.json`（各項目の点、強み、弱み、誰が見たか）。
- 立体試作の段階（ブロックアウト）では、高級感と装飾造形は「最終モデルで伸びる余地」を別に書く。85 点に届かない案を届いたことにしない。

## コンセプトの作り方（立体試作）
- `design/tools/axiom_kit.py` の部品で 1 案 = 1 ファイル。流れる面は `Spine` と `K.skin`（断面がなめらかに変わる胴体、面に沿うパネル・線）、機械部品は輪郭の押し出し（`K.prof`、穴あき可）や回転体。見本は第 2 回が `design/concepts_r2/s01_zephyr.py`、第 1 回が `design/concepts/c01_meridian.py`。
- 描画: `orchestrator/tools/run_blender.ps1 -Script design/tools/build_concepts.py -ScriptArgs "--dir design/concepts_r2 --concepts s03 --out <一時フォルダ> --views hero,side,sil,top --quality preview|draft|final"`（`--dir` を省くと第 1 回）。
- 比較シート: `design/tools/make_sheets.py --src <描画フォルダ> --out design/review --tag R2 --label "ROUND 2  STREAMLINE" [--scores design/concepts_r2/scores.json]`。
- 1 つのコンセプトファイルを同時に 2 人が編集しない。

## してはいけないこと
実在の製品・ロゴ・作品に似せる／有料素材や有料生成枠の追加購入／実用兵器の構造・給弾・照準の再現／HUD の人物検知・追跡枠・ロックオン・角度校正・弾道補正。
