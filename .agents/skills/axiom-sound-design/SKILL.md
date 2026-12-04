---
name: axiom-sound-design
description: Sound design for AXIOM-01 (S-19) - original synthesis plus only commercially usable and redistributable material, licence log, loudness and low-frequency safety, 3D spatial audio on avatars, mute mode. サウンド、効果音、ライセンス記録、音量、重低音、消音モード。
---

# Sound Design（サウンドデザイン）

担当部門: 音響制作部門 ／ 主担当 AI: Gemini ／ 関連要件: S-01, S-02, S-15, S-19, S-22

## 使用条件
- 効果音の設計・合成・素材調査・音量調整・AudioSource 設計・消音モードの作成のとき。
- VFX のタイミングは `axiom-particle-vfx`、メニューの Audio カテゴリは `axiom-ui-hud-design`。

## 必要な知識
- 音の一覧（S-19）: リアル寄りで重厚／3D 空間オーディオ／重低音／金属接触音／精密な機械駆動音／装甲展開音／電磁チャージ風／チャージ率連動音／発射 VFX 用／残響／残留電流音／金属のきしみ／蒸気／冷却音／Overdrive 専用音／粒子化収納音／音量調整／消音モード。
- システム音声（ナレーション等）は入れない。
- 素材方針: オリジナル合成音源＋**商用利用可かつ再配布可**の素材だけ。全素材のライセンスを記録（S-19, S-30）。
- 安全: 過度な音量・重低音を防ぐ。数値の目標値（LUFS・ピーク dB・低域上限 Hz）は仕様書に無いため、試作で決め、決まるまで 要確認。
- 時間（S-15）: チャージ 3 秒、冷却 8 秒。チャージ率連動音はチャージ進行に応じてピッチ／音量が変わる設計。
- VRChat アバターの音: AudioSource は PC ランク表で Excellent 1／Good 4／Medium 8／Poor 8（ローカル `vrchat-performance-budget` の limits.md、2026-12-03 取得）。同時に鳴る音の数に注意。アバターでは C# は動かず、Animator が AudioSource の有効化・音量を制御する。
- 検証環境: Unity 2022.3.22f1、VRChat SDK 3.10.5。AudioLink 3.1.2 は導入済みだが本案件での利用は 要確認（S-19 に無い）。
- 配布形態は UnityPackage（S-30）。サウンドの容量は 要確認（テクスチャとは別、予算表に記載）。

## 実行手順
1. 入力: `design/vfx/timeline_standard.md`、S-19 の音一覧。出力先 `audio/`。
2. 音台帳 `audio/sound_list.json`: ID、用途、トリガー（Animator 状態）、長さ、ループ有無、空間設定（3D／2D）、最大距離、由来（original／licensed）。
3. 合成: 外部ライブラリに頼らず Python 等で作る場合は `audio/synth/`（スクリプト）→ `audio/original/`（WAV）。スクリプトは乱数シード固定で再現可能にする。
4. 素材を使う場合: 提供元の利用規約を読み、商用可・再配布可・クレジット要否を確認。確認できない素材は使わない。
5. ライセンス台帳 `audio/LICENSE_LOG.csv`: ファイル名、由来、作者、ライセンス名、URL（開いて確認したものだけ）、商用可、再配布可、クレジット文、確認日、確認者。全ファイルに 1 行。original は「自作」と合成スクリプトのパスを書く。
6. 音量調整: 全音を同一基準でラウドネス測定し `audio/loudness_report.json`（各音の積分ラウドネスとピーク）。低域は 0 ではなく、上限（要確認）を超えない EQ を適用。
7. 3D 空間: 本体の位置に AudioSource を置く設計。距離減衰カーブ、最大距離、同時発音数を `audio/spatial_spec.md` に。同時 AudioSource 数は上の表を超えない。
8. 消音モード: Expression Menu の Audio カテゴリにスイッチを作り、全 AudioSource を止める Animator 仕様を `audio/mute_spec.md` に。音量調整（段階）も同様。
9. `audio/` の成果物の版・SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- S-19 の全音が台帳に存在し、システム音声が 0。
- `LICENSE_LOG.csv` に未記入行が 0、商用不可・再配布不可の素材が 0。
- すべての音が同一基準でラウドネス測定済みで、最大値が決めた上限以内（上限値は 要確認 → 決定後に記入）。
- 消音モードで全音が止まる（Unity 上で確認。未確認は「未検証」）。
- 同時に鳴る AudioSource が 8 以下（PC ランクの Poor 上限に合わせた最大値。目標は少ないほどよい）。

## 禁止事項
- 実在兵器の実録音の流用、実用兵器の発射・装填の音響仕様・機構の説明（S-01）。音は架空の装飾演出。
- 有料サンプル・有料サウンドパック・利用規約が曖昧な素材、再配布不可の素材の使用。追加 API 費用、認証制限の回避、鍵の記載、根拠のない主張（S-02）。
- 実在作品・実在企業のサウンドロゴの模倣。耳を傷める音量・超低域の常時再生。
- ライセンスを確認せずに素材を `audio/` に置くこと。

## 検証方法
- ラウドネス測定スクリプトの JSON（`audio/loudness_report.json`）と、`validation/` の素材ライセンス検査（S-25）で台帳の欠落を機械検査。
- Unity 2022.3.22f1 でトリガー順・距離減衰・消音を再生確認し `reviews/sound_unity_check.md` に記録。Gemini がサウンドを最終確認（S-29）。実機 PCVR は Phase 18 まで「未検証」。

## 失敗時の対処
- 低域が強すぎる → 高域通過と EQ で下げ、ピークを再測定。
- ループに継ぎ目 → ゼロ交差で切り直し、クロスフェード。
- ライセンスが確認できない → その素材を削除し、自作合成で置換（有料購入はしない）。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-02, S-15, S-19, S-22）
- 公式: https://creators.vrchat.com/avatars/avatar-performance-ranking-system/（Performance Ranks、確認済み）
- ローカル検証済み Skill: `vrchat-performance-budget`、`vrchat-avatar-engineering`
