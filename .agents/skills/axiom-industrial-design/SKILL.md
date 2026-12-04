---
name: axiom-industrial-design
description: Hard-surface form language, exterior panel layout, decorative (fictional) mechanisms, visual design of moving armour and low-density 3D mock-ups for AXIOM-01. インダストリアルデザイン、外装パネル、分割線、可動装甲の見た目、立体試作、デザイン統一。
---

# Industrial Design（インダストリアルデザイン）

担当部門: デザイン部門 インダストリアルデザイン課 ／ 主担当 AI: Claude ／ 関連要件: S-01, S-09, S-10, S-11, S-12, S-18

## 使用条件
- D4（採用案の外観資料）と D5/D6（Blender 低密度の立体試作・複数方向確認）の作業、外装パネル分割・可動外装・内部装飾の形を決めるとき。
- 12 案のコンセプト出し（D1）は `axiom-concept-art`、配点は `axiom-art-direction` を読む。Blender のモデリング手順そのものは別 Skill（Blender Hard Surface）。

## 必要な知識
- 対象は VRChat PCVR 専用の完全オリジナル SF レールガン型の**非機能**アバター小道具。内部は架空の装飾造形とアニメーションだけ（S-01）。
- 基本外観（S-10）: 手持ちサイズ／長銃身 SF シルエット／比較的コンパクトな本体／変形型外装／内部装飾メカ露出／透明な内部鑑賞窓／精密なパネル分割／可動装甲／新品状態。
- 3 テーマ融合: WHITE TITANIUM × INDUSTRIAL PROTOTYPE × BLACK GOLD。
- 座標: 単位メートル。Blender で +X = 銃口側（前）、+Z = 上、+Y = 左。原点はグリップ付け根の中心。
- 三角面予算（S-11、Ultra 600,000 以下）: 外装・装甲 140,000／内部装飾メカ 130,000／可動外装 85,000／長銃身外装・排熱装飾 65,000／ホログラムスコープ 45,000／配線・細部 40,000／マガジン小道具 30,000／弾薬鑑賞 25,000／ディスプレイ 15,000／予備 25,000。品質別は High 300,000／Optimized 100,000／Lightweight 50,000 以下。
- 収納は 2 方式（S-18）: 外装が自動変形して背中へ／分解・粒子化。変形は Animator と Constraint で作る見た目だけの動き。
- 同じ .blend を複数 AI が同時に編集しない（S-06）。試作は `blender/` 配下の自分の担当ファイルだけ。

## 実行手順
1. 入力: `design/concepts/` の承認済み 3 案（D3 でユーザーが選んだ 1 案）と `design/cmf/` の素材指定。出力先は `design/industrial/`（無ければ作る）。
2. 形の言語表 `design/industrial/form_language.md` を作る: 主半径・面取り幅の段階（大・中・小の 3 段）・パネル隙間の幅・曲面と平面の比率・繰り返しモチーフ（最大 3 種）。外装と内部装飾で同じ表を使う。
3. 分割線図 `design/industrial/panel_layout_v1.png`（側面・上面・正面）を描く。パネルごとに ID（例 `ARM_L_03`）、厚み、奥行き、可動か固定かを表に書く。
4. 可動外装の動き表 `design/industrial/motion_table.md`: パネル ID／回転軸（座標は上記）／可動範囲（度）／順番／干渉相手。展開と収納の両状態を図示する。
5. 内部装飾メカ（歯車・シャフト・コイル風の飾り）は「何も駆動しない装飾」として設計。透明窓から見える範囲だけ密度を上げ、見えない面は削る（S-12）。
6. Blender で低密度の立体試作 `blender/prototype/axiom01_proto_v01.blend` を作り、予算の各区分に概算三角面を割り当てて合計を記録（`design/industrial/budget_estimate.json`）。
7. 12 方向＋展開／収納状態の確認レンダーを `design/industrial/renders/` に出す。問題をパネル ID 付きで `reviews/industrial_notes.md` に書き、直して版を上げる。
8. 固定（D7）: 版・SHA-256 を `orchestrator/artifact_manifest.json` に記録し、3D 制作部門へ形の言語表と動き表を渡す。

## 品質基準
- 試作の合計見積もり 600,000 三角面以下（60 万を使い切る必要はない）。
- 可動パネルの展開・収納アニメーションで貫通・干渉が 0 件（視覚確認＋動き表の干渉相手欄が埋まっている）。
- 3 段の面取り幅だけを使い、全パネルが形の言語表に従う。プリミティブの寄せ集めに見える箇所が 0。
- 12 方向すべてでシルエットが長銃身 SF 形として読める。アバターの手に収まる大きさ（実寸は D3 の承認案で確定、未確定なら 要確認）。
- 外装と内部装飾が同じデザイン言語（表の項目で説明できる）。
- 透明な内部鑑賞窓から見える内部装飾が、近距離（手元の距離）でも密度の不統一なく見える。
- 試作のオブジェクト名は英数字とアンダースコアだけで、パネル ID と一致している。

## 禁止事項
- 実用兵器の製造設計・実際に機能する発射／給弾機構・弾薬の製造構造・弾道計算・実用照準機能の設計（S-01）。内部は架空の装飾だけ。
- 既存の 3D 武器モデルの流用・実在製品の形の模倣（完全新規）。
- 追加費用 0 USD を破る有料素材・有料サービスの利用、根拠のない主張（実測していない数値を事実として書く）、鍵・認証情報の記載（S-02）。
- 他 AI が編集中の .blend を同時に開いて保存すること。承認前（D3 前）に D4 以降へ進むこと。

## 検証方法
- Blender 5.3.0 ヘッドレスで三角面・オブジェクト数を数え `design/industrial/budget_estimate.json` へ。法線・非多様体は `validation/` の検査スクリプトとローカル Skill `blender-qa-kit`（`bqa.ps1`）の JSON verdict で判断。
- 12 方向レンダーを目視し、結果を `reviews/industrial_notes.md` に Critical/High/Medium/Low で記録。AI の採点だけで合格にしない（S-09）。

## 失敗時の対処
- 三角面が予算超過 → 見えない面・内部の過密部を削り、区分間の配分を総監督へ相談。
- 可動パネルが干渉 → 回転軸か順番を動き表で直す。それでも無理なら隙間幅を 1 段上げる。
- シルエットが平板 → 長銃身側の段差か可動装甲の張り出しで強弱を付ける（色変更は不可）。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-09〜S-12, S-18）、`documentation/skill_template.md`
- ローカル検証済み Skill: `blender-hardsurface-modeling`、`blender-qa-kit`、`precision-modeling`
- Blender 5.3.0 / Unity 2022.3.22f1 / VRChat SDK 3.10.5 の環境前提（実測は `documentation/environment_report.md`）
