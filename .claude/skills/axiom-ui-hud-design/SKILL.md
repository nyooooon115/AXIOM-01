---
name: axiom-ui-hud-design
description: Hologram HUD (S-14), decorative reticles, circular charge gauge, body display, Expression Menu with 8 categories (S-20), icons and typography for AXIOM-01. HUD、レティクル、チャージゲージ、本体ディスプレイ、Expression Menu、アイコン、書体。
---

# UI and HUD Design（UI・HUD デザイン）

担当部門: デザイン部門 UI・HUD デザイン課 ／ 主担当 AI: GPT・Gemini ／ 関連要件: S-01, S-14, S-15, S-19, S-20, S-22

## 使用条件
- ホログラム HUD、装飾レティクル、本体ディスプレイ、メニュー構成、アイコン、文字の設計のとき。
- 実装（Animator・パラメータ）は Unity 統合部門の Skill（VRChat Avatar SDK、Modular Avatar）。

## 必要な知識
- HUD 要素（S-14）: 透明投影面／起動・格納演出／装飾レティクル（サークル・クロス・シェブロン・MOA 風の装飾表記・ドットの見た目変更）／発光色・輝度調整／円形チャージゲージ／数値表示／残留熱ゲージ／冷却表示／状態表示／本体ディスプレイ連動／演出後の残像／色収差／映像ノイズ。
- **HUD の除外事項（再掲、S-01）**: 人物検知なし／四角い追跡枠なし／ターゲットロックなし／実用的な角度校正なし／弾道補正なし。リアルタイムカメラは原則なし（S-14, S-22）。MOA 風表記は装飾で、測定や補正として機能させない。
- 演出操作（S-15）: HandGun = チャージ、ThumbsUp = 発射 VFX 演出、Fist = キャンセル。チャージ 3 秒、冷却 8 秒。プリセット Standard／Hold／Overdrive。チャージ状態を本体ディスプレイ・HUD・発光ライン・内部装飾コアに反映。プレイヤーの視点は揺らさない。
- Expression Menu（S-20）: 8 カテゴリ Equipment／Mode／Optics／Magazine／Effects／Audio／Showcase／Settings、各カテゴリにオリジナルアイコン。VRChat は 1 メニューに最大 8 コントロール（公式 "Expressions Menu and Controls" で確認）。必要ならサブメニュー。
- 同期（S-22）: 同期パラメータ 64 bit 以内が目標。ローカル `vrchat-avatar-engineering` の基準では Bool 1 bit／Int 8 bit／Float 8 bit。個人的な HUD 設定はローカル優先。
- 動的ライト初期 OFF、アバターに任意のランタイム C# は載らない（シェーダーと Animator で動かす）。

## 実行手順
1. 入力: 承認案、`design/cmf/cmf_spec_v1.md`（発光色）、`design/brand/brand_guide_v1.md`（書体）。出力先 `design/hud/`。
2. HUD 画面設計 `design/hud/hud_layout_v1.png`: 投影面の寸法（m、手元から見た想定。実寸は試作後に確定、未定は 要確認）と要素配置。各要素に ID（`HUD_GAUGE_CHARGE` 等）。
3. 装飾レティクル 4 種以上を `design/hud/reticles/` に作成（サークル・クロス・シェブロン・MOA 風）。見た目切替は Unity 側の選択で、判定機能を持たせない。
4. 円形チャージゲージ: 0〜100 %を 3 秒のチャージ時間と対応づけた仕様 `gauge_spec.md`（開始・満了・キャンセル時の見た目）。残留熱ゲージは冷却 8 秒に対応。
5. 演出タイムライン `design/hud/hud_timeline.md`: 起動・格納・チャージ・発射後の残像・色収差・映像ノイズ。閃光軽減モード時に弱める項目（点滅・高輝度）を明記（`axiom-particle-vfx` と共通）。
6. Expression Menu 構成表 `design/hud/menu_structure.json`: 8 カテゴリ×コントロール（種類、パラメータ名、型、同期の有無、bit 数）。1 メニュー 8 以内。合計同期 bit を算出して 64 以下を確認。
7. アイコン 8 枚（各カテゴリ）＋必要なサブメニュー分を `design/hud/icons/` に。統一ルール（線幅・角丸・色）を `icon_rules.md` に。
8. 文字: 日本語・英語対応（S-21）。書体のライセンスを確認し `release/licenses/` に記録。未確認は 要確認。版・SHA-256 をマニフェストへ。

## 品質基準
- HUD の全要素が S-14 の一覧に対応し、除外 5 項目に当たる要素が 0（レビューで確認）。
- メニュー: 8 カテゴリすべてにオリジナルアイコン、1 メニュー当たり 8 コントロール以内。
- 同期 bit 合計 64 以下（暫定目標）。超過時は理由と代替案を記載。
- 小さいゲージ・数値が 1 m 程度の距離で読める（Blender／Unity の接写で確認、判定は目視）。
- 閃光軽減モードで点滅・高輝度の要素が弱まる記述がある。
- 本体ディスプレイ・発光ライン・内部装飾コアが、チャージ状態を同じ値で反映する対応表がある。
- ジェスチャー（HandGun／ThumbsUp／Fist）の競合確認結果と、Unity 側で変更できる設定の記載がある。

## 禁止事項
- 人物検知・四角い追跡枠・ターゲットロック・実用的な角度校正・弾道補正・リアルタイムカメラを HUD に入れること（S-01, S-14）。実用照準機能や弾道計算の表示も不可。
- 実在ゲーム・実在 HUD・実在兵器の UI のトレース。実在書体の無断使用。
- 有料アイコン素材・有料書体の使用、追加 API 費用、認証情報の記載、根拠のない主張（S-02）。
- 動いていない機能を動くと書くこと。HUD に任意の C# を載せる設計。

## 検証方法
- `menu_structure.json` を Python で検査（カテゴリ 8、1 メニュー 8 以内、bit 合計）。スクリプトが無ければ `validation/` に追加依頼。
- Unity 2022.3.22f1・VRChat SDK 3.10.5 上の実メニュー確認は Unity 統合部門の結果を `reviews/hud_unity_check.md` へ。未実施は「未検証」。
- HUD 画像を Gemini（ビジュアル）、構成を GPT（技術）が確認（S-29）。

## 失敗時の対処
- 8 コントロールを超える → サブメニュー化し Settings 等へ移す。
- bit が 64 超 → Float を Int 化、同期不要な設定をローカル専用にする。
- 文字が潰れる → 文字高と投影面を大きくするか数値表示を減らす。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-14, S-15, S-20, S-22）
- 公式: https://creators.vrchat.com/avatars/expression-menu-and-controls/（Expressions Menu and Controls、確認済み）
- ローカル検証済み Skill: `vrchat-avatar-engineering`、`shader-vfx-engineering`
