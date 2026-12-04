---
name: axiom-performance
description: Performance targets and measurement for AXIOM-01 (S-22) - 64 synced bits, 16 material slots, 20 renderers, 128 MB texture memory, 1,500 particles, lights off, no realtime camera, no runtime C#, quality-tier prefabs. 最適化、同期ビット、Renderer 数、テクスチャメモリ、品質別 Prefab。
---

# Performance Optimization（性能最適化）

担当部門: 技術開発部門・品質管理部門 ／ 主担当 AI: GPT・Codex（Claude も検査） ／ 関連要件: S-11, S-22, S-25

## 使用条件
- 数値の目標を確認する、削る、品質別 Prefab を作る、最適化の前後を測るとき。
- 目標値は**暫定**（S-22）。試作と実測で調整し、変更は総監督が仕様書に反映する。

## 必要な知識
- S-22 の目標: 同期パラメータ **64 bit 以内**／Ultra 三角面 **600,000 以下**／マテリアルスロット **16 以下**／Renderer **20 以下**／テクスチャメモリ **128 MB 以下**／同時パーティクル **1,500 以下**／動的ライト**初期 OFF**／リアルタイムカメラ**なし**／任意のランタイム C# **なし**。
- 品質別三角面（S-11）: Ultra 600,000／High 300,000／Optimized 100,000／Lightweight 50,000。**すべて PCVR 専用**。
- 参考: VRChat PC のランク表（ローカル Skill `vrchat-performance-budget` の記載。Poor 上限は三角形 70k、材質 32、テクスチャ 150 MB 等）より本案件の目標は大きい。案件の目標が優先され、ランク表は「他プレイヤーの見え方」の参照だけ。Safety 設定で非表示になる可能性がある（S-22）。
- 品質別 Prefab は Unity で選び、不要なモデルをアバターに含めない（S-22）。
- 個人の HUD 設定はローカル優先、共通 Animator 状態で視覚・音響を連動。
- 閃光軽減・VFX 品質（Ultra/High/Low）は `axiom-shader-dev` と連動。

## 実行手順
1. 入力: Blender 原本・FBX・Unity Prefab。出力: `validation/performance_report.json` と `.md`（作成予定、S-25）。
2. ベースライン計測（最適化前）: 三角面、オブジェクト数、Renderer 数、マテリアルスロット、テクスチャ枚数×解像度×圧縮、パーティクル最大数、同期 bit、ライト数を取る。
3. 同期 bit: Expression Parameters の Synced 合計を Unity で数える。`unity_tool.ps1` の `synced_parameter_bits`（ローカル Skill `unity-vrchat-validation`）。64 を超えたらパラメータを統合（Int にまとめる等）。
4. Renderer: 同素材・同アニメで動くパーツは 1 メッシュに結合。動く部位は別 Renderer を残す。20 以下になるまで見直し。
5. マテリアル: 同素材を共有、アトラス化（`axiom-pbr-materials`）。16 以下。
6. 透明: 透過は内部鑑賞窓と HUD のみ。不要なアルファ・Cull Off・GrabPass を除去。
7. パーティクル: システムごとの Max Particles を合算し 1,500 以下。品質別に係数（Ultra 1.0／High 0.6／Low 0.3、暫定）を掛ける。
8. ライト: すべて既定 OFF。リアルタイムカメラ・ミラー・ランタイム C# を入れない。
9. 品質別 Prefab: `unity/Prefabs/AXIOM01_<Ultra|High|Optimized|Lightweight>.prefab`（作成予定）。各 Prefab に他の LOD メッシュを含めない。
10. 最適化後に同じ計測をして差分を表にし、`orchestrator/artifact_manifest.json` に記録。

## 品質基準
- S-22 の全項目を満たす（数値で pass/fail）。超過は Critical として扱う。
- 品質別 Prefab が S-11 の三角面を満たし、Prefab 内に不要モデルなし。
- 前後比較で見た目の劣化が許容内（同一カメラ画像で目視）。
- 計測 JSON にツール名・日時・入力ファイルの SHA-256。

## 禁止事項
- 実用兵器の機能追加を目的とした最適化・機構実装（S-01）。内部は装飾。
- 追加費用の発生、有料プロファイラ・有料素材（S-02: 0 USD）。
- 測っていない数値を成功として書く、推測値を実測と書く（S-02）。
- 利用上限・認証制限の回避、秘密情報の記録、ユーザー既存ファイルの上書き（S-02）。
- 数値を満たすためにランタイム C#・リアルタイムカメラ・ワールド専用機能を使うこと（S-22）。

## 検証方法
- `unity_tool.ps1`（Unity temp プロジェクト）で Renderer／材質／bit を数える。Blender 側は `bqa.ps1`。
- 計測表を `validation/performance_report.md` に出力（前後・目標・pass/fail）。
- 実機 FPS・VRAM は Phase 18 の PCVR 確認まで「未検証」。

## 失敗時の対処
- bit 超過 → 排他のモードを 1 つの Int に統合、ローカルだけでよい設定は同期しない。
- Renderer 超過 → 結合可能なパーツを結合、品質 Low では装飾を削る。
- テクスチャ超過 → 圧縮形式・解像度の見直し、不要マップ削除（`axiom-uv-baking`）。
- 3 回直らなければ総監督へ。

## 参考資料
- VRChat Creators ドキュメント（creators.vrchat.com）の Avatar Performance Ranks 項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `vrchat-performance-budget`、`unity-vrchat-validation`、`vrchat-avatar-engineering`。
- `documentation/MASTER_SPEC.md` S-11、S-22、S-25。
