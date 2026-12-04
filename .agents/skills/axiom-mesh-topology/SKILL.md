---
name: axiom-mesh-topology
description: Mesh topology rules for AXIOM-01 - manifold checks, intentional non-manifold, duplicate vertices, normals, n-gons, shading fixes, hidden-face removal and LOD tiers (Ultra 600k / High 300k / Optimized 100k / Lightweight 50k). トポロジー、非多様体、法線、重複頂点、LOD、三角面削減。
---

# Mesh Topology（メッシュ品質と LOD）

担当部門: 3D 制作部門 ／ 主担当 AI: Claude Code ／ 関連要件: S-11, S-12, S-25

## 使用条件
- モデルの数値検査で警告が出たとき、シェーディングが不自然なとき、品質別モデルを作るとき。
- 新規造形の途中では `axiom-blender-hard-surface` を先に読む。

## 必要な知識
- 品質別の三角面上限（S-11）: Ultra 600,000／High 300,000／Optimized 100,000／Lightweight 50,000。すべて PCVR 専用。
- 自動検査項目（S-25）: 三角面数、オブジェクト数、メッシュ破損、**意図しない非多様体**、重複頂点、法線、UV。
- 非多様体が意図的な場合: ホログラム・HUD の面、デカール板、カード状の装飾（板 1 枚）、透明窓の薄板。これらは `NM_` 接頭辞で命名し、一覧を `validation/nonmanifold_allowlist.json`（作成予定）に書く。
- ハードサーフェスの平面 n-gon は表示上は許容できるが、変形する部位・曲面・ベベルを受ける面は四角形か三角形にする。
- 座標: +X = 前、+Z = 上、+Y = 左、スケールは適用済み。

## 実行手順
1. 入力: `blender/` の .blend。まず `bqa.ps1` の meshqa（ローカル Skill `blender-qa-kit`）で数値を出す。
2. 重複頂点: 距離 0.0001 m 未満をマージ（`bmesh.ops.remove_doubles`）。装飾の微小部品は意図的に近い頂点があるので、マージ前後の頂点数と見た目を比較する。
3. 非多様体: 辺を共有する面が 3 枚以上、穴、ぶら下がり頂点を列挙。許可リスト外は修正（穴は塞ぐ、内部の二重面は削除）。
4. 法線: 外向きに統一（Recalculate Outside）。反転面は目視で確認し、**閉じていないメッシュでは自動再計算を盲信しない**。
5. シェーディング: Smooth by Angle（目安 30°前後、要調整）+ Weighted Normal。黒ずみ・段差は面の追加ではなく、法線・エッジフローの修正で直す。
6. 隠れ面削除: 他の部品に完全に埋まる面、ビューからも内部鑑賞窓からも見えない面を削除。内部装飾は窓から見える範囲だけ高密度にする。
7. LOD 作成: Ultra を正本とし、High → Optimized → Lightweight の順に作る。Decimate（Planar → 必要時のみ Collapse）を使い、シルエット・パネル分割・刻印の主要線は保つ。
8. 各 LOD を `blender/lod/axiom01_<tier>.blend`（作成予定）に別ファイルで保存し、三角面数を JSON に出す。
9. 出力: 検査 JSON と LOD ごとの SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- 三角面: Ultra ≤ 600,000／High ≤ 300,000／Optimized ≤ 100,000／Lightweight ≤ 50,000。
- 許可リスト外の非多様体 0、重複頂点 0（許容誤差 0.0001 m、要調整）。
- 法線反転 0、スケール 1。
- 近接鑑賞（Ultra/High）で黒ずみ・面の段差が目視でない。
- LOD 間でシルエットの差が小さい（同一カメラの重ね合わせ画像で目視）。
- 全 LOD に同じ座標系・原点を使う。

## 禁止事項
- 実用兵器の製造設計や、機能する機構のためのトポロジー設計（S-01）。内部は架空の装飾。
- 既存の 3D 武器モデルの流用（S-01）。
- 有料ツール・有料アドオン・有料素材の使用（S-02: 0 USD）。
- 未検証を成功と書く、ユーザー既存ファイルの上書き、秘密情報の記録（S-02）。
- LOD を作るために正本（Ultra）を破壊的に編集すること。必ず別名保存。
- 60 万三角面を使い切るために無意味な分割をすること（S-11）。

## 検証方法
- `bqa.ps1 meshqa` の JSON（verdict）で合否。取れない数値は推測しない。
- 同一カメラのレンダー（Ultra と各 LOD）を並べて `validation/renders/` に保存。
- 三角面数は Blender の評価後メッシュ（修飾子適用後）で数える。

## 失敗時の対処
- Decimate で刻印や段差が消える → 該当パーツを除外して残りだけ削減。
- 法線が壊れる → Custom Split Normals を消してから Weighted Normal を再設定。
- 非多様体が減らない → 内部の二重面や孤立頂点が原因。選択して削除。
- 3 回直らなければ総監督へ。

## 参考資料
- Blender Manual（docs.blender.org）の Decimate、Weighted Normal、Mesh Analysis の項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `blender-asset-qa`、`blender-qa-kit`、`blender-hardsurface-modeling`。
- `documentation/MASTER_SPEC.md` S-11、S-12、S-25。
