---
name: axiom-brand-design
description: Original AXIOM INDUSTRIES logo, product logo, serial numbers, engravings, fictional decorative warning labels, package and manual design for AXIOM-01, with strict originality. ブランド、ロゴ、製造番号、刻印、警告ラベル、パッケージ、マニュアル意匠。
---

# Brand Design（ブランドデザイン）

担当部門: デザイン部門 ブランドデザイン課 ／ 主担当 AI: GPT ／ 関連要件: S-01, S-02, S-10, S-17, S-30

## 使用条件
- ロゴ・製品ロゴ・刻印・製造番号・警告ラベル・パッケージ・マニュアルの見た目を作るとき。メニューアイコンは `axiom-ui-hud-design`。
- 色・素材は `axiom-cmf-design`、刻印を載せるパネルは `axiom-industrial-design` と合わせる。

## 必要な知識
- 架空メーカー: AXIOM INDUSTRIES。製品: PROJECT AXIOM-01（鑑賞用弾薬小道具は「AX-K01 KINETIC」、S-17）。すべて架空。
- 刻印・製造番号は S-10 で必須。ただし新品状態（汚れ・摩耗表現なし）。
- 成果物の一覧（S-30）にオリジナルロゴ・日本語／英語マニュアル・ライセンス一覧が含まれる。
- ファイル名は英数字とアンダースコア。版と SHA-256 を `orchestrator/artifact_manifest.json` に記録（座標・単位の取り決め）。
- テクスチャ上のロゴ・刻印は Decal マップ（S-13）として扱う。本体 4K、鑑賞用小道具 2K。
- 警告ラベルは「世界観の装飾」であり、実在の安全規格・認証マーク・法的表示に見せない。

## 実行手順
1. 入力: 承認済み案と `design/cmf/cmf_spec_v1.md`。出力先 `design/brand/`。
2. ブランド基本表 `design/brand/brand_guide_v1.md`: ロゴの意味（1 行）、最小サイズ、余白、使用色（CMF の色 ID を参照）、使ってよい書体の候補（ライセンス確認済みのもの、未確認は 要確認）。
3. ロゴ案: AXIOM INDUSTRIES のロゴマークと AXIOM-01 製品ロゴをベクターで 5 案以上作成し `design/brand/logo/` に保存。選定理由を記録。
4. 類似確認: 実在企業・実在製品のマークに似ていないかを、既知の著名ロゴとの目視比較と検索（無料の範囲）で確認し、結果を `design/brand/originality_check.md` に残す。確認できない場合は「未検証」と書く。
5. 製造番号の書式を決める: 例として「AX01-<4 桁連番>-<英字 1 字>」のような架空の形式を `design/brand/serial_format.md` に定義（実在企業の採番規則を模倣しない）。
6. 刻印・ラベル配置図 `design/brand/engraving_map.png`: パネル ID ごとに刻印内容・文字高（mm）・位置を指定。警告ラベルは文言を日本語・英語併記で `design/brand/labels_text.md` に。
7. パッケージ（箱・ケース）とマニュアル表紙の意匠を `design/brand/package/`、`design/brand/manual_cover/` に作成。本文の執筆は別工程。
8. Decal 用の白黒マスクを `design/brand/decals/` に出力し、3D 制作部門へ渡す。

## 品質基準
- ロゴは単色・小サイズ（刻印想定）でも判読できる（目視。最小サイズを表に記載）。
- 実在ブランドとの類似点が 0（比較結果の記録あり、または「未検証」と明記）。
- 製造番号・刻印の全文が表にあり、綴りの誤りが 0。
- 警告ラベルの全文が架空・装飾であると注記され、実在規格名を含まない。
- すべてのファイルに版と SHA-256 がマニフェストに記録されている。
- 日本語・英語マニュアル表紙で同じロゴ・色・書体が使われている。
- 刻印の配置が `design/industrial/panel_layout_v1.png` のパネル ID と 1 対 1 で対応している。

## 禁止事項
- 実在企業・実在製品・実在兵器メーカーのロゴや書体意匠の模倣、既存作品の固有名詞の流用。
- 実用兵器の取扱説明・弾薬の製造情報に見える文言、機能する仕様の記載（S-01）。ラベルは世界観の装飾に限る。
- 有料フォント・有料素材の使用、ライセンス不明の書体や画像の使用、鍵・認証情報の記載、根拠のない主張（S-02）。
- 汚れ・剥がれなど経年劣化の刻印表現（新品状態）。

## 検証方法
- `design/brand/originality_check.md` の比較表を Claude が最終確認（S-29 の一貫性担当）。
- 書体ライセンスは `release/licenses/`（無ければ作成、一覧は S-30 に含まれる）へ記録。要確認は残す。
- Blender／Unity 上で刻印が読めるか接写レンダー（`design/brand/renders/`）で確認。Unity 上の見え方は未実施なら「未検証」。

## 失敗時の対処
- ロゴが既存マークに似る → 形の骨格（比率・分割）から作り直し、比較を再記録。
- 刻印が潰れる → 文字高を上げるか、字数を減らす。Decal の解像度を見直す。
- 書体のライセンスが確認できない → 使わず、無料で再配布可と確認できるものか自作の字形に替える。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-02, S-10, S-17, S-30）、`documentation/skill_template.md`
- 隣接 Skill: `axiom-cmf-design`, `axiom-ui-hud-design`
- ローカル検証済み Skill: `shader-vfx-engineering`（Decal・マテリアル）
