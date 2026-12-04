---
name: axiom-uv-baking
description: UV layout and texture baking for AXIOM-01 - 4K body / 2K props, texel density, padding, 9-map list, Cycles bake CPU vs GPU (3 GB GTX 1050 locally, use Colab or CPU for big maps), 128 MB texture memory target. UV、ベイク、テクセル密度、パディング、テクスチャ解像度。
---

# UV and Texture Baking（UV とテクスチャベイク）

担当部門: 3D 制作部門 ／ 主担当 AI: Claude Code ／ 関連要件: S-13, S-22, S-25

## 使用条件
- UV 展開、テクセル密度の調整、高ポリ→低ポリのベイク、マップ書き出しをするとき。
- マテリアルの値設計は `axiom-pbr-materials`、LOD 作成は `axiom-mesh-topology`。

## 必要な知識
- 解像度（S-13）: 本体 4K（4096）PBR、鑑賞用小道具（マガジン・弾薬）2K（2048）PBR。アトラスと共通マテリアルを使う。
- マップ一覧: Base Color／Metallic／Roughness／Normal／AO／Emission／Heat Mask／Material Mask／Decal。必要なものだけ作る。
- テクスチャメモリ目標 **128 MB 以下**（S-22）。非圧縮 RGBA8 の 4096×4096 は 64 MiB（ミップなし）、圧縮（BC7 など）は約 16 MiB、ミップ込みで約 1.33 倍。Unity の圧縮設定で実測して確定（要確認）。
- ローカル GPU は GTX 1050 3 GB。Cycles の GPU ベイクは動作するが、4K の大マップ・高密度ソースは VRAM 不足の恐れ。**大きいベイクは Colab か CPU で行う**。
- Colab は永続サーバーではない（S-04）。ベイク結果は Drive に保存し、GitHub には保存先・版・SHA-256 だけを書く（S-23）。
- 座標・命名: 英数字とアンダースコア。UV 名は `UVMap`（第 1）、`UVMap_Decal`（第 2、必要時のみ）。

## 実行手順
1. 入力: ディテール込みの Ultra モデル（高）と、LOD・低ポリ（`blender/lod/`）。出力: `textures/<map>_<atlas>_<res>.png`（作成予定のパス）。
2. シーム: 硬いエッジ・素材境界・隠れた位置に切る。ミラー部は左右で UV を重ねない（刻印・製造番号が反転するため）。
3. 展開: Angle Based か Minimum Stretch。島の歪みを数値で確認（ローカル Skill `blender-retopology-uv`、`bqa.ps1 meshqa` の `uv_outside_0_1_ratio` など）。
4. テクセル密度: 近接鑑賞部位（外装・窓・刻印）は高め、背面・内側は低めに段階を決め、同一段階内は揃える。基準値（px/m）は試作で決め、`textures/texel_density.json`（作成予定）に記録。値は要確認。
5. パディング（マージン）: 4K で 8〜16 px を目安、2K で 4〜8 px（暫定、ミップで縁が混ざらない値を実測）。
6. ベイク: `blender/scripts/` のヘッドレススクリプトで実行（`axiom-blender-python`）。Cycles、`--device CPU|GPU` を引数化。色の入る Base Color はカラー、他は Non-Color で保存。
7. 順序: Normal → AO → （Curvature 等が必要なら）→ Base Color/Roughness/Metallic。Heat Mask と Material Mask は塗りまたはスクリプト生成の 8bit グレー/RGB。
8. パック: Metallic/Roughness/AO を 1 枚にまとめるかは Unity 側シェーダーの入力に合わせる（`axiom-shader-dev`、要確認）。
9. 大きい解像度は低解像度（512〜1K）で試作→最終だけ 4K/2K（S-24）。
10. メモリ計算を `validation/texture_memory.json` に出す（枚数×解像度×圧縮）。

## 品質基準
- 全 UV が 0〜1 内、重なりなし（意図的ミラー除く）、島間パディングが上記以上。
- 4K 本体は 1 アトラス基本、2K 小道具、全体のテクスチャメモリ ≤ 128 MB（計算値）。
- Normal マップが Unity の表記に合う（OpenGL / DirectX の Y 方向を確認）。
- 近接レンダーでシームが目立たない、ベイクの黒ずみ・縁の滲みがない。
- 製造番号・刻印が読める向きで反転していない。

## 禁止事項
- 実在兵器・実在メーカーの刻印・図面のテクスチャ流用（S-01）。内部装飾は架空の意匠。
- 有料テクスチャ・有料素材・有料 Colab VM の使用（S-02: 0 USD）。
- 利用上限・認証制限の回避、認証情報の保存（S-02, S-27）。
- 未検証を成功と書く、ユーザー既存ファイルの上書き（S-02）。
- GPU メモリ不足を無視して再試行を繰り返すこと（CPU か Colab に切替える）。

## 検証方法
- `bqa.ps1 meshqa` の UV 指標、UV レイアウト画像（`render --uv`）を `validation/renders/` に保存。
- `validation/texture_memory.json` の合計 ≤ 128 MB を確認。
- Unity 取り込み後の実メモリは Unity 側で確認（未実施なら「未検証」）。

## 失敗時の対処
- ベイクで CUDA out of memory → タイル小さく・解像度下げ・`--device CPU`、または Colab。
- Normal が潰れる／反転 → 低ポリの法線、Cage（Extrusion）距離、Y 方向の設定を確認。
- シームが見える → パディング増、シームを隠れ位置へ、ミップ込みで確認。
- 3 回直らなければ総監督へ。

## 参考資料
- Blender Manual（docs.blender.org）の Baking（Cycles）項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `blender-retopology-uv`、`shader-vfx-engineering`、`blender-qa-kit`。
- `documentation/MASTER_SPEC.md` S-13、S-22、S-23。
