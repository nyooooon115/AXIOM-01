---
name: axiom-art-direction
description: Scoring rubric (S-09, 100 points, target 85+), narrowing 12 concepts to 3, user-approval comparison material, and keeping the three themes fused. アートディレクション、採点、12案から3案、承認用比較資料。
---

# Art Direction（アートディレクション）

担当部門: デザイン部門 コンセプトアート課（アートディレクション）／ 主担当 AI: Gemini ／ 関連要件: S-09, S-10, S-26, S-29

## 使用条件
- D2（12 案→3 案）、D3（ユーザー承認用資料）、D6（試作レンダーの再採点）のとき。
- 案を描く作業は `axiom-concept-art`、立体化は `axiom-industrial-design`。

## 必要な知識
- 採点表（S-09、合計 100 点、目標 85 点以上）:
  | 項目 | 配点 |
  |---|---|
  | シルエット | 20 |
  | オリジナリティ | 15 |
  | 高級感 | 15 |
  | 装飾造形 | 15 |
  | 変形演出 | 10 |
  | VFX との一貫性 | 10 |
  | アバターとのバランス | 10 |
  | ブランドの一貫性 | 5 |
- AI の採点だけで合格にしない。画像と立体試作を実際に見て確かめる（S-09）。
- 融合する 3 テーマ: WHITE TITANIUM × INDUSTRIAL PROTOTYPE × BLACK GOLD。どれか 1 つが欠けた案は融合不足。
- D3 のユーザー承認は必須。重要な仕様変更だけユーザー承認を求め、通常の改善は自律で進める（S-02）。

## 実行手順
1. 入力: `design/concepts/C01_sheet.png`〜`C12_sheet.png` と `variation_matrix.md`。出力先 `design/concepts/scoring/`。
2. 12 案を 8 項目で採点し `design/concepts/scoring/scores_v1.json`（案 ID、項目別点、合計、根拠 1 行）に保存。根拠のない満点を付けない。
3. 3 テーマ融合チェック: 各案で「白チタン感／試作機感／黒×金の配分」を 3 段階（弱・中・強）で記入。いずれかが「弱」の案は減点理由を明記。
4. 上位から 3 案を選ぶ。ただし 3 案が互いに似ない（シルエットか変形方式が違う）ように調整し、理由を `shortlist_rationale.md` に書く。
5. 承認用比較資料を作る: `design/concepts/approval/compare_3.png`（同じ角度の側面・正面・展開時を横並び）、`compare_3_table.md`（採点表・長所・短所・推奨 1 案）。
6. ユーザーへ提示: 推奨案を先頭に、3 案と採点を平易な日本語で示し承認を求める。結果は `reviews/design_approval.md` に日時付きで記録（承認前は D4 に進まない）。
7. D6 では試作レンダー（`design/industrial/renders/`）で再採点し、`scores_prototype_v1.json` に保存。目標 85 点未満の項目は修正指示を `reviews/` に出す。
8. 採用案の版・SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- 採点は 8 項目すべてに点と根拠があり、配点上限を超えない（合計 100 以下）。
- 採用案は試作段階で合計 85 点以上。85 未満は修正して再採点。
- 3 案は互いに区別でき（シルエットか変形方式が異なる）、全案が 3 テーマを「中」以上で含む。
- 承認用資料が同一角度・同一照明で比較できる。
- 承認の記録（日時・選ばれた案 ID）が `reviews/design_approval.md` にある。

## 禁止事項
- 実用兵器の設計・機能する機構・弾道計算・実用照準の評価軸を採点に持ち込むこと（S-01）。内部は装飾として評価。
- ユーザー承認前に採用案を確定して D4 以降を進めること。AI の採点だけでの合格判定。
- 有料素材・有料サービスの利用（追加 0 USD）、実行していない確認を済みと書くこと、認証情報の記載（S-02）。
- 他の AI の採点を無断で書き換えること（別ファイルで版を分ける）。

## 検証方法
- `scores_*.json` の合計と各項目上限を Python で機械検査（`validation/` に検査があればそれを使う、なければ 要確認）。
- 比較画像を目視し、角度・照明の一致を確認して `reviews/design_approval.md` に記載。最終レビューでは Gemini がビジュアルを担当（S-29）。

## 失敗時の対処
- 3 案が似てしまう → 採点 4〜6 位から違うシルエットの案を 1 案入れ替え、理由を記録。
- 85 点に届かない → 最低点の項目の担当（造形は Claude、VFX は Gemini）へ具体的な修正点付きで差し戻す。
- ユーザーが全案を却下 → 却下理由を記録し、D1 の差分軸を変えて再出し（色替えは不可）。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-09, S-10, S-26, S-29）、`documentation/skill_template.md`
- 隣接 Skill: `axiom-concept-art`, `axiom-cmf-design`, `axiom-industrial-design`
