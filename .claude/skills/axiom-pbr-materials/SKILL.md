---
name: axiom-pbr-materials
description: PBR material plan for AXIOM-01 - 7 project materials, metallic/roughness ranges, shared materials and atlases, max 16 material slots, Inspector-exposed colours, Heat Mask and Material Mask. PBR、マテリアル、金属質感、ロゴ刻印、カラー変更、マテリアルスロット。
---

# PBR Materials（PBR マテリアル）

担当部門: CMF デザイン課・3D 制作部門 ／ 主担当 AI: Gemini・Claude ／ 関連要件: S-10, S-13, S-16, S-22

## 使用条件
- マテリアルの割り当て、共有化、アトラス化、Inspector 公開色の設計、Heat Mask / Material Mask の設計をするとき。
- シェーダーのコードは `axiom-shader-dev`、ベイクは `axiom-uv-baking` を読む。

## 必要な知識
- 7 素材（S-10）: ホワイトセラミック／ブラックチタン／ゴールド／ブラッシュドメタル／シルバーメタル／カーボンファイバー／透明ガラス風。微細な加工痕・ヘアライン・刻印・製造番号あり、汚れ・経年劣化なし。
- マテリアルスロットは **16 以下**（S-22）。Renderer は 20 以下。
- カラー変更は **Unity Inspector のみ**（S-10）。公開する色は 3 系統: 外装色、金属色、発光色（S-13）。
- テクスチャ: 本体 4K、鑑賞用小道具 2K（S-13）。マップ: Base Color／Metallic／Roughness／Normal／AO／Emission／Heat Mask／Material Mask／Decal。
- Unity は Built-in RP、VRChat PC。lilToon 2.3.4 が使える環境だが、熱・HUD は独自シェーダー（`axiom-shader-dev`）。
- Blender 5.3 では `Material.use_nodes` が DeprecationWarning（6.0 削除予定）。

## 実行手順
1. 入力: 造形済み .blend、CMF 資料（`design/`）。出力: `textures/material_plan.json`（作成予定）と Blender 上のマテリアル。
2. 素材ごとの目安範囲（**暫定値、Unity 上の見え方で調整**）:
   - ホワイトセラミック: 金属 0.0、粗さ 0.15〜0.35
   - ブラックチタン: 金属 0.9〜1.0、粗さ 0.30〜0.50
   - ゴールド: 金属 1.0、粗さ 0.20〜0.40
   - ブラッシュドメタル: 金属 1.0、粗さ 0.35〜0.55、ヘアラインは Normal と異方的な Roughness 変化
   - シルバーメタル: 金属 1.0、粗さ 0.15〜0.35
   - カーボンファイバー: 金属 0.0〜0.2、粗さ 0.25〜0.45（織り目は Normal）
   - 透明ガラス風: 金属 0.0、粗さ 0.0〜0.1、アルファは最小限（透明部は 1〜2 面）
3. 共有化: 同じ素材は 1 マテリアルにまとめ、色違い・摩耗違いは Material Mask（素材 ID を色で持つマップ）で分ける。
4. アトラス: 本体用 4K 1 枚、鑑賞用小道具（マガジン・弾薬）2K 1 枚を基本に、スロット 16 以下に収める。
5. Heat Mask: 部位ごとの熱の乗りやすさ（0 = 熱が乗らない、1 = 最も赤熱）をグレースケールで持つ。銃身・排熱装飾を白寄りにする。
6. Material Mask: R/G/B/A に素材グループ（例: 外装色／金属／発光／その他）を割り当て、Inspector 色の乗算先を決める。
7. 発光色: Emission マップは「白＝色が乗る」にして、Unity 側で色と強度を掛ける。
8. 命名: `AX_<素材>_<用途>`（例: `AX_BlackTitanium_Body`）。英数字とアンダースコアのみ（座標・単位の取り決め）。
9. スロット数・Renderer 数を .blend のレポートで確認し、`orchestrator/artifact_manifest.json` に記録。

## 品質基準
- マテリアルスロット ≤ 16、Renderer ≤ 20。
- 金属 0 と 1 の中間値が「汚れ」以外の理由なく残らない（金属／非金属の分離）。
- 同一素材は全パーツで同じ見え方（接写で目視）。
- 色変更は Inspector の 3 系統だけで完結し、テクスチャを焼き直さない。
- 新品状態（目立つ汚れ・傷なし）。

## 禁止事項
- 実在メーカー・実在兵器のロゴ・刻印・型番の流用（S-01 新規性）。ブランドは架空の AXIOM INDUSTRIES。
- 実用兵器の機能を示す表記（弾道・照準の実用的表記）（S-01）。
- 有料テクスチャ・有料素材の使用、追加費用（S-02: 0 USD）。素材のライセンス未確認での使用（S-02）。
- 未検証を成功と書く、ユーザー既存ファイルの上書き、秘密情報の記録（S-02）。

## 検証方法
- 素材比較ボード（同じライティングで 7 素材を並べたレンダー）を `validation/renders/` に保存し、目視。
- スロット数・テクスチャ解像度は `bqa.ps1` の snapshot JSON、メモリは `axiom-performance` の計算式。
- Unity 上での見え方は未検証なら「未検証」と明記。

## 失敗時の対処
- 金属が黒く潰れる → 反射元（環境）が無い。ライティング・リフレクションプローブ側を確認、粗さを下げすぎない。
- スロットが 16 を超える → 同素材を統合、小パーツをアトラスへ。
- 色が Inspector で変わらない → Material Mask の割り当てミス。
- 3 回直らなければ総監督へ。

## 参考資料
- Unity マニュアル（docs.unity3d.com）の Standard Shader 入力項目（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `shader-vfx-engineering`、`vrchat-performance-budget`。
- `documentation/MASTER_SPEC.md` S-10、S-13、S-22。
