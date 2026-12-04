---
name: axiom-particle-vfx
description: Heat and VFX design and handoff for AXIOM-01 (S-16 list), quality tiers Ultra/High/Low, mandatory flash-reduction mode, 1,500-particle budget, concept to Unity Particle System. パーティクル、熱表現、赤熱、陽炎、蒸気、閃光軽減、VFX 品質別。
---

# Particle VFX（パーティクル VFX）

担当部門: VFX コンセプト課／VFX 制作部門 ／ 主担当 AI: Gemini・GPT ／ 関連要件: S-01, S-15, S-16, S-22

## 使用条件
- 熱・発光・粒子・シェーダー演出の設計、Unity Particle System への引き渡し、品質別 VFX と閃光軽減モードの作成のとき。
- 色は `axiom-cmf-design`、HUD 連動は `axiom-ui-hud-design`、音のタイミングは `axiom-sound-design` と合わせる。

## 必要な知識
- 最重要品質項目（S-16）: 持続レーザーより「瞬間的な発光と残留熱の美しさ」。
- VFX 一覧: 瞬間的な閃光／細い発光軌跡／空間に残る熱線風／残留粒子／衝撃波風／残留電流／火花／外装の赤熱／白熱→赤熱の色変化／熱変色／陽炎／空間歪み風／排熱装甲の展開／蒸気／装飾冷却機構の回転／冷却完了時の復帰／Overdrive 専用演出。
- 方式: 部位別ヒートマスク＋カスタムシェーダー。物理シミュレーションではなくアーティスト調整の視覚演出。
- 品質 3 段階: Ultra／High／Low。**閃光軽減モード必須**。
- 時間: チャージ 3 秒、冷却 8 秒。プリセット Standard／Hold／Overdrive（S-15）。発射は ThumbsUp、キャンセルは Fist。反動風アニメは本体のみ、**プレイヤーの視点は揺らさない**。
- 予算目標（S-22）: 同時パーティクル 1,500 以下、動的ライト初期 OFF、リアルタイムカメラなし、任意のランタイム C# なし。
- 参考（VRChat PC ランク表、ローカル `vrchat-performance-budget` の limits.md、2026-12-03 取得）: Total Particles Active は Excellent 0／Good 300／Medium 1,000／Poor 2,500。1,500 は Poor 域のため、PCVR 専用の意図的な目標として扱い、他プレイヤー側の表示は VRChat のセーフティ設定の範囲（S-22）。Particle Systems の数は 0/4/8/16、Lights は 0/0/0/1。
- 検証環境: Unity 2022.3.22f1（Built-in RP）、VRChat SDK 3.10.5。DX11 前提。
- 「空間歪み風」「陽炎」は見た目の表現。実機で歪みの負荷を測るまで 要確認。

## 実行手順
1. 入力: `design/cmf/` の発光色、`design/hud/hud_timeline.md`。出力先 `design/vfx/`。
2. VFX 台帳 `design/vfx/vfx_list.json`: S-16 の 17 項目それぞれに ID（`VFX_FLASH` 等）、発生トリガー（Animator 状態）、継続秒、最大同時粒子数、使う手段（Particle／シェーダー／発光マテリアル）、Ultra／High／Low の差分、閃光軽減時の差分。
3. 粒子予算表 `design/vfx/particle_budget.md`: 全 VFX が同時に最大になる最悪ケースの合計を計算し 1,500 以下に収める。Overdrive は別行。
4. タイムライン `design/vfx/timeline_standard.md`（Standard／Hold／Overdrive）: チャージ 3 秒の発光立ち上げ → 発射 → 残留熱 → 冷却 8 秒 → 復帰。
5. 色変化（白熱→赤熱→元の色）のカーブを `design/vfx/heat_curve.json`（時間、色、Emission 強度）で定義。部位別ヒートマスクの範囲を `heat_mask_spec.md` に（Heat Mask は S-13 のマップ）。
6. 閃光軽減モード仕様 `flash_reduction.md`: 点滅を禁止し、輝度ピークを下げ、フラッシュを緩やかなフェードに置換。具体的な割合は試作で決め、決まるまで 要確認。
7. Unity 引き渡し: パーティクルは Prefab 化（`unity/` 配下）、品質別 3 種の Prefab とパラメータ名を `design/vfx/unity_handoff.md` に。シェーダー変更は技術部門へ。
8. 版・SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- S-16 の 17 項目すべてが台帳に存在し、Low でも「閃光・赤熱・冷却完了」が成立する。
- 粒子予算の最悪ケース合計が 1,500 以下（表で計算が検証できる）。
- 閃光軽減モードで急激な全画面級の点滅が 0、輝度ピーク低減が目視で確認できる。
- 動的ライトが初期状態で OFF。カメラ視点の揺れが 0。
- Ultra／High／Low の差がレンダー比較で判別できる。

## 禁止事項
- 実用兵器の発射機構・弾道・命中判定の再現や説明。VFX は非機能の視覚演出（S-01）。
- 他プレイヤーの画面を過負荷にする設計・Safety 設定の回避。閃光軽減モードを省略すること。
- 有料 VFX パッケージ・有料素材の使用、出所不明のテクスチャ、追加費用、認証情報の記載、根拠のない主張（S-02）。
- 実行時 C#・リアルタイムカメラ・常時点灯の動的ライト。

## 検証方法
- Unity 2022.3.22f1 の Profiler／アバター検査（ローカル `unity-vrchat-validation` の particle_* counts）で粒子数・Particle System 数を実測し `validation/` の JSON に出力。未実測は「未検証」。
- 品質別 3 種と閃光軽減の 動画／連番画像を `design/vfx/previews/` に出し、Gemini がビジュアルを確認（S-29）。実機（PCVR）確認は Phase 18 まで「未検証」。

## 失敗時の対処
- 粒子数超過 → 寿命短縮・発生数削減・メッシュパーティクルをシェーダー表現へ置換。Low から削る。
- 赤熱が白飛び → Emission の HDR 強度を下げ、ブルームに頼らず色相を残す。
- 陽炎の負荷が高い → 面積を絞るか High／Low では非表示にする。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-15, S-16, S-22）
- 公式: https://creators.vrchat.com/avatars/avatar-performance-ranking-system/（Performance Ranks、確認済み）
- ローカル検証済み Skill: `shader-vfx-engineering`、`vrchat-performance-budget`、`unity-vrchat-validation`
