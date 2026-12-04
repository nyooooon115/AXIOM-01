---
name: axiom-shader-dev
description: Unity Built-in RP ShaderLab/HLSL for AXIOM-01 on VRChat PC - per-part heat shader (white-hot to red-hot), hologram HUD shader, heat haze, flash-reduction mode, Inspector properties, offline compile checks. シェーダー、ヒートマスク、赤熱、ホログラム、陽炎、閃光軽減。
---

# Shader Development（シェーダー開発）

担当部門: 技術開発部門・VFX 制作部門 ／ 主担当 AI: GPT・Codex ／ 関連要件: S-13, S-14, S-16, S-22

## 使用条件
- `shaders/` のカスタムシェーダー（熱、HUD、陽炎、発光）を書く・直すとき。
- 色・粗さの値設計は `axiom-pbr-materials`、パーティクルは別 Skill（Particle VFX）。

## 必要な知識
- 環境: Unity 2022.3.22f1、Built-in RP、VRChat SDK 3.10.5、PC（DX11）専用。lilToon 2.3.4 は本体質感の候補で、熱・HUD は独自シェーダー。
- アバターに載るのは標準機能のみ。ランタイム C# なし、**ワールド専用の機能（ワールドのライトマップ、Udon 連携、リアルタイムカメラ）に依存しない**（S-22）。
- 熱表現は**物理シミュレーションではなくアーティストが調整できる視覚演出**（S-16）。部位別 Heat Mask + カスタムシェーダー。
- 色変化: 白熱 → 赤熱（熱変色、陽炎、空間歪み風も）。**閃光軽減モード必須**（S-16）。VFX 品質 Ultra／High／Low。
- HUD（S-14）: 透明投影面、色収差、映像ノイズ、残像、円形チャージゲージ、残留熱ゲージ。人物検知・追跡枠・ターゲットロック・弾道補正は入れない（S-01）。
- 同時パーティクル 1,500 以下、動的ライト初期 OFF（S-22）。

## 実行手順
1. 出力先: `shaders/AX_Heat.shader`、`shaders/AX_HoloHUD.shader`、`shaders/AX_HeatHaze.shader`（作成予定のファイル名）。1 ファイル 1 シェーダー。
2. 共通プロパティ名（Inspector 公開、英数字＋アンダースコア）:
   - 色: `_ExteriorColor`、`_MetalColor`、`_EmissionColor`
   - 熱: `_HeatAmount`（0〜1）、`_HeatMask`、`_HeatWhite`、`_HeatRed`、`_HeatGlowIntensity`
   - HUD: `_HudColor`、`_HudBrightness`、`_Aberration`、`_NoiseAmount`、`_AfterimageAmount`
   - 安全: `_FlashSafe`（0/1）
3. Heat シェーダー: Heat Mask のサンプル値 × `_HeatAmount` で温度 t を作り、白（高 t）→ 赤（中 t）→ 元色（0）へ補間。閃光軽減が ON なら最大輝度を下げ、明滅の頻度を上げない（変化はなだらかに）。
4. HUD シェーダー: 透明（Cull/ZWrite 設定は最小の透過範囲）、色収差は RGB の UV を少しずらして表現、ノイズは時間 + UV のハッシュ、残像は `_AfterimageAmount` で前フレーム風のずれを表現（実カメラ・GrabPass に頼らない）。
5. 陽炎: GrabPass は重いので使うなら 1 か所だけにして Low 品質で OFF。代替として、法線ノイズによる疑似歪みを薄い板に当てる。
6. 品質切替: 品質ごとの `shader_feature`（Ultra/High/Low）。VRChat のアバターでは未使用バリアントの数に注意し、組み合わせは増やしすぎない。
7. アニメーションからの駆動: マテリアルプロパティを Animator で動かす（ランタイム C# 不要）。名前はアニメ側と一致させる（`axiom-animation-rigging`）。
8. オフライン検査（Unity を起動せず）: `d3dcompiler` 相当のコンパイル（ローカルの検査環境）で DX11 向け構文・未定義識別子を確認。起動確認は temp プロジェクトのみ。結果は `validation/shader_compile.json`（作成予定）。
9. 版・SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- 全シェーダーがオフライン／Unity で警告 0・エラー 0（実行していなければ「未検証」）。
- Inspector 公開プロパティが上記の名前で揃い、既定値で破綻しない。
- 閃光軽減 ON で、輝度のピークと変化速度が通常より明確に下がる（比較画像）。
- Low 品質で GrabPass を使わず、パーティクルとの合計が 1,500 以下の前提を満たす。
- HUD に追跡・ロック・補正の表示要素がない（目視）。

## 禁止事項
- 実用兵器の機能（実用照準、ターゲットロック、人物検知枠、弾道補正の HUD）（S-01）。
- 既存の有料・他人のシェーダーのコード流用、検査していない外部シェーダーの使用（S-02）。
- 有料アセット・追加費用（S-02: 0 USD）。秘密情報の混入、ユーザー既存ファイルの上書き（S-02）。
- 未検証を成功と書くこと（S-02）。
- ワールド専用機能・ランタイム C# への依存（S-22）。

## 検証方法
- オフラインコンパイル結果 JSON、Unity temp プロジェクトでのマテリアルレンダー（ローカル Skill `unity-vrchat-validation` の `unity_tool.ps1`）。
- 通常／閃光軽減の比較画像、Low/High/Ultra の比較画像を `validation/renders/` に。
- 実機（PCVR）の見え方は Phase 18 まで「未検証」。

## 失敗時の対処
- マゼンタ表示 → コンパイルエラー。ログの行番号を確認、`#pragma target` を見直す。
- アバターでシェーダーが消える → VRChat の許可・フォールバック条件を確認（要確認）。
- 全体が白飛び → 加算の合計が大きすぎる。HDR をクランプし、`_HeatGlowIntensity` を下げる。
- 3 回直らなければ総監督へ。

## 参考資料
- Unity マニュアル（docs.unity3d.com）の ShaderLab／Built-in シェーダー項（URL は未取得のため資料名のみ）。
- VRChat Creators ドキュメント（creators.vrchat.com）の Avatar シェーダー・性能項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `shader-vfx-engineering`、`unity-vrchat-validation`。
- `documentation/MASTER_SPEC.md` S-14、S-16、S-22。
