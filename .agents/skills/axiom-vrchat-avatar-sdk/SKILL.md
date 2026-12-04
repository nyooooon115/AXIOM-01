---
name: axiom-vrchat-avatar-sdk
description: Use for VRChat SDK3 avatar work on PROJECT AXIOM-01 - FX layers, Expression Menu/Parameters, sync bit budget, gesture mapping, HUD local settings, avatar sounds. エクスプレッションメニュー、パラメーター、ジェスチャー、同期ビット。
---

# VRChat Avatar SDK（VRChat アバター SDK）

担当部門: Unity 統合部門 ／ 主担当 AI: GPT・Gemini ／ 関連要件: S-14, S-15, S-18, S-19, S-20, S-22

## 使用条件
- Animator/FX レイヤー、Expression Menu・Parameters、ジェスチャー、サウンド設定、Constraint による持ち替えを作る・直すとき。
- Editor ツール側のコードだけの作業は `axiom-unity-editor`、MA での導入は `axiom-modular-avatar`。

## 必要な知識
- 環境: VRChat SDK 3.10.5（com.vrchat.base + com.vrchat.avatars）、Unity 2022.3.22f1。PCVR 専用。
- **アバターに任意のランタイム C#・Udon は載らない**。動きは Animator／Constraint／Particle／Shader／Audio で作る（S-22）。
- Expression Menu: **1 メニューのコントロールは最大 8 個**（公式ページで確認済み）。S-20 の 8 カテゴリ（Equipment／Mode／Optics／Magazine／Effects／Audio／Showcase／Settings）は、各カテゴリ内の項目が 8 を超えたらサブメニューに分ける。
- 同期パラメーター: Bool = 1 bit、Int/Float = 8 bit（公式で確認済み）。**プロジェクト目標は 64 bit 以内**（S-22）。SDK 側の上限値は `VRCExpressionParameters.MAX_PARAMETER_COST` を Unity で読んで記録する（数値の固定は 要確認）。
- ジェスチャー割当（S-15）: HandGun=チャージ、ThumbsUp=発射 VFX、Fist=キャンセル。チャージ 3 秒、冷却 8 秒。プリセット Standard／Hold／Overdrive。
- 同期しない（ローカル専用）: HUD の色・輝度・配置などの個人設定。
- 動的ライト初期 OFF、リアルタイムカメラなし、同時パーティクル 1,500 以下、マテリアルスロット 16 以下、Renderer 20 以下（S-22）。

## 実行手順
1. パラメーター表を `unity/docs/parameters.csv` に作る: 名前（接頭辞 `AX01/`）・型・同期の有無・保存の有無・bit・既定値・使う場所。
2. 同期は必要最小限。数値表示（チャージ率・残留熱）は **Int/Float を増やさず**、Animator 内の状態から表示を導く。同期合計が 64 bit を超えたらまとめ直す（例: モードを 1 つの Int に）。
3. FX レイヤーは目的別に分割（Charge／Fire／Cool／HUD／Stow／Magazine）。ジェスチャー判定は Gesture パラメーターで遷移し、チャージ中の取消は Fist を最優先にする。
4. ジェスチャー競合確認: 既存アバター側で HandGun/ThumbsUp/Fist が別ギミックに使われていないか Setup Manager の競合検査で一覧化し、`unity/docs/gesture_conflicts.md` に記録。競合時は割当を変更できるよう、割当を Int パラメーター 1 つ（0〜n）＋Animator の分岐で切替えられる設計にする。
5. 持ち替え・収納（背中／腰／手）は Constraint（Parent/Position/Rotation）と Animator で仮想的に行う。物理挙動は保証しない（S-18）。
6. サウンドは AudioSource を 3D 空間設定で。最大距離と音量を控えめにし、消音モード（Settings の項目）を用意（S-19）。
7. Expression Menu を JSON で設計 → アセット化。各カテゴリにオリジナルアイコン。出力: `unity/menus/axiom01_menu.asset`、設計図 `unity/docs/menu_tree.md`。
8. 閃光軽減モードをパラメーターの 1 つとして持ち、HUD と VFX の輝度を下げる（S-16）。

## 品質基準
- 同期 bit 合計 ≤ 64（超過は不合格、理由を書いて総監督に相談）。
- どのメニューも直下のコントロール ≤ 8。
- すべての同期パラメーターが Animator またはメニューで実際に使われている（未使用 0）。
- 全パラメーター名が `AX01/` で始まる（衝突 0）。
- ジェスチャー 3 種すべてで状態遷移が到達可能、Fist で必ず待機に戻る。
- 視点を揺らす処理が 0（S-15）。

## 禁止事項
- 実用兵器の設計、機能する発射・給弾、弾道計算、実用照準、HUD の人物検知・四角い追跡枠・ターゲットロック・弾道補正を作らない。内部は架空の装飾（S-01）。
- 他プレイヤーに迷惑な過大音量・重低音・強い点滅を作らない。
- 追加費用 0 USD、有料素材・有料 API 禁止、認証情報を入れない、実行していない検証を成功と書かない、ユーザーの既存ファイルを上書きしない、外部サービスの新権限はユーザー承認（S-02）。
- 既存アバターの Animator・メニュー・パラメーターを直接書き換えない（`axiom-modular-avatar` の方式で追加のみ）。

## 検証方法
- `validation/unity_batch.ps1` の `synced_parameter_bits` と `synced_parameter_bits_max`（ローカルスキル unity-vrchat-validation の検査と同じ項目）を JSON で確認。
- メニュー走査: `validation/check_menu.py` で各メニューのコントロール数を数える（出力 `validation/out/menu_*.json`）。
- Gesture Manager 3.9.9 で状態遷移を目視（結果は `reviews/` に画像）。VRChat 実機未確認の項目は「未検証」。

## 失敗時の対処
- アップロードできない（パラメーター超過）→ 未使用パラメーターを削除、まとめる。
- ジェスチャーが反応しない → レイヤー重みと Write Defaults、既存アバターの上書きレイヤーを確認。
- 3 回直らなければ総監督へ。

## 参考資料
- VRChat Expression Menu and Controls: https://creators.vrchat.com/avatars/expression-menu-and-controls/
- `documentation/MASTER_SPEC.md` S-15, S-20, S-22
- ローカルスキル: vrchat-avatar-engineering, vrchat-performance-budget, unity-vrchat-validation
