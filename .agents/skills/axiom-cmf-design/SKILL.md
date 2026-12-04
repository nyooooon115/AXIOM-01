---
name: axiom-cmf-design
description: Colour, material and finish design for AXIOM-01 - white ceramic, black titanium, gold, brushed/silver metal, carbon fibre, glass-like; new condition with fine machining marks; Inspector-only colour changes. CMF、配色、金属質感、セラミック、カーボン、表面加工、ヘアライン。
---

# CMF Design（色・素材・仕上げ）

担当部門: デザイン部門 CMF デザイン課 ／ 主担当 AI: Gemini・Claude ／ 関連要件: S-10, S-12, S-13, S-22

## 使用条件
- D4（配色・素材・刻印位置の資料）、D5/D6（試作へのマテリアル割り当て）、テクスチャ制作前の仕様決めのとき。
- 発光・熱の色は `axiom-particle-vfx`、ロゴは `axiom-brand-design` と色を揃える。

## 必要な知識
- 素材 7 種（S-10）: ホワイトセラミック／ブラックチタン／ゴールド／ブラッシュドメタル／シルバーメタル／カーボンファイバー／透明ガラス風。
- 状態: 新品。微細な加工痕・ヘアライン・刻印・製造番号は入れる。目立つ汚れ・経年劣化は入れない。
- 3 テーマ: WHITE TITANIUM（主面）× INDUSTRIAL PROTOTYPE（加工痕・試作感）× BLACK GOLD（締め色と差し色）。
- テクスチャ（S-13）: 本体 4K PBR、鑑賞用小道具 2K PBR。使うマップは Base Color／Metallic／Roughness／Normal／AO／Emission／Heat Mask／Material Mask／Decal から必要なものだけ。アトラスと共通マテリアルを使う。
- 予算目標（S-22）: マテリアルスロット 16 以下、テクスチャメモリ 128 MB 以下。参考: VRChat PC ランク表の Material Slots は Excellent 4／Good 8／Medium 16／Poor 32（ローカル `vrchat-performance-budget` の limits.md、2026-12-03 取得）。
- カラー変更は **Unity Inspector からだけ**（S-10, S-13）。外装色・金属色・発光色をマテリアルのプロパティで公開。実行時に色を変える UI やスクリプトは作らない。
- 検証済み環境: Unity 2022.3.22f1、lilToon 2.3.4（標準候補）。カスタムシェーダー採用は技術部門と決定、未決なら 要確認。
- 色空間は Linear。

## 実行手順
1. 入力: 承認済み 1 案（`design/concepts/approval/` と `reviews/design_approval.md`）。出力先 `design/cmf/`。
2. `design/cmf/cmf_board_v1.png`（素材見本 7 種を球とパネルで 1 枚に並べる）と `cmf_spec_v1.md` を作る。
3. 仕様表 `design/cmf/material_table.json`: 素材 ID／用途部位（パネル ID）／Base Color（sRGB の 16 進）／Metallic／Roughness の範囲／仕上げ（ヘアラインの向き・加工痕の間隔 mm）／Inspector 公開プロパティ名。
4. 色の割合: 主面（白セラミック＋白チタン）、副面（ブラックチタン・カーボン）、差し色（ゴールド）の比率を決め、`cmf_spec_v1.md` に書く。ゴールドは細い面に限り、白飛びを避ける。
5. 微細加工痕: ヘアライン方向を部位ごとに指定（長銃身は X 方向に沿わせる等）。刻印位置は `axiom-brand-design` の指定と照合。
6. マテリアル共通化: スロットを 16 以下にまとめ、素材 ID とスロットの対応表を `design/cmf/slot_map.json` に保存。
7. Blender の試作へ割り当て、同一照明で 12 方向レンダー（`design/cmf/renders/`）。接写で金属質感と加工痕を確認。
8. 版・SHA-256 を `orchestrator/artifact_manifest.json` に記録し、3D 制作・技術部門へ渡す。

## 品質基準
- 7 素材すべてが見本に存在し、隣り合う素材の質感が接写で区別できる。
- 汚れ・傷・錆・経年表現が 0 件（目視）。ヘアライン・加工痕・刻印は存在する。
- マテリアルスロット 16 以下、Ultra のテクスチャメモリ 128 MB 以下（実測は `validation/` の結果。未実測は「未検証」）。
- 色プロパティはすべて Inspector 公開で、実行時スクリプト依存が 0。
- 3 テーマの比率が仕様書に数字で書かれ、レンダーで主面が白系と読める。

## 禁止事項
- 実在企業の塗装名・ロゴ配色の模倣、実在兵器の塗装・迷彩の流用（完全オリジナル）。
- 実用兵器の部材仕様・材料強度の主張（S-01）。素材は見た目の設計のみ。
- 有料テクスチャ・有料素材の購入、出所不明のスキャン素材の利用、認証情報の記載、根拠のない数値の記載（S-02）。
- ゲーム内で色を変える機能の追加（Inspector のみ）。

## 検証方法
- Unity 2022.3.22f1 上で Inspector のプロパティが全部動くか確認（結果 `reviews/cmf_unity_check.md`、未確認は「未検証」）。
- スロット数・テクスチャメモリは `validation/` の自動検査 JSON と、ローカル `unity-vrchat-validation` の counts を使う。
- 12 方向レンダーと接写を Gemini（ビジュアル）と Claude（マテリアル）が確認。

## 失敗時の対処
- 金属が黒つぶれ／白飛び → Roughness 範囲と環境光のテスト条件を見直し、ゴールドの Base Color を下げる。
- スロット超過 → 素材をアトラス化し、Material Mask で部位別に色分け。
- Quest 用に削る提案が出ても PCVR 専用なので不要（品質別は Ultra／High／Optimized／Lightweight のポリゴンで対応）。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-10, S-12, S-13, S-22）
- ローカル検証済み Skill: `shader-vfx-engineering`（lilToon・PBR）、`vrchat-performance-budget`
- 公式: https://creators.vrchat.com/avatars/avatar-performance-ranking-system/（Performance Ranks、取得確認済み）
