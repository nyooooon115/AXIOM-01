---
name: axiom-concept-art
description: Worldbuilding, silhouettes and 12 genuinely different concept variations (not recolours) plus concept sheets for AXIOM-01. コンセプトアート、世界観、シルエット、12案、コンセプトシート。
---

# Concept Art（コンセプトアート）

担当部門: デザイン部門 コンセプトアート課 ／ 主担当 AI: Gemini ／ 関連要件: S-01, S-09, S-10

## 使用条件
- D0（世界観・ブランド・デザイン言語）と D1（12 種類のコンセプト）、D4 の外観資料作りのとき。
- 採点・絞り込みは `axiom-art-direction`、素材・色は `axiom-cmf-design`、立体化は `axiom-industrial-design` を読む。

## 必要な知識
- 架空メーカー AXIOM INDUSTRIES の、VRChat PCVR 専用・完全オリジナル SF レールガン型の非機能アバター小道具（S-01）。
- 基本外観（S-10）: 手持ちサイズ／長銃身型 SF シルエット／コンパクトな本体／変形型外装／内部装飾メカ露出／透明な内部鑑賞窓／精密なパネル分割／可動装甲／新品状態。
- 3 テーマ: WHITE TITANIUM × INDUSTRIAL PROTOTYPE × BLACK GOLD を全案で融合させる。
- 素材: ホワイトセラミック／ブラックチタン／ゴールド／ブラッシュドメタル／シルバーメタル／カーボンファイバー／透明ガラス風。汚れ・経年劣化は描かない。
- 12 案は「色違い不可」。外観・装飾・シルエット・素材の組み合わせのうち、少なくとも 2 軸が他案と異なること（本プロジェクトの運用基準）。
- 座標・向き: 側面図は +X（銃口）を右向きに統一。単位メートル。

## 実行手順
1. D0: `design/concepts/world_brief.md` に世界観 1 ページ（AXIOM INDUSTRIES の位置づけ、試作機という設定、デザインの合言葉 3 語）を書く。実在企業・実在製品・既存作品の固有名詞は使わない。
2. シルエット探索: `design/concepts/silhouettes/` に白黒のシルエットを 24 枚以上（目安）描き、似たものを統合して 12 本を選ぶ。
3. 差分表 `design/concepts/variation_matrix.md` を作る: 案 ID（C01〜C12）× 軸（全体シルエット／長銃身の形／変形方式／装飾モチーフ／主素材の配分／窓の位置）。同じ値の並びが 2 案で一致したら作り直す。
4. 各案のコンセプトシート `design/concepts/C01_sheet.png` 〜 `C12_sheet.png`: 側面・正面・上面・展開時・収納時の 5 面、素材メモ、特徴 3 行。
5. 画像生成にプロンプトを使う場合は `design/concepts/prompts/Cxx.txt` に保存。生成物の利用規約を確認し、無料枠内だけで作る。
6. 12 案一覧 `design/concepts/overview_12.png` と差分表を `axiom-art-direction` へ渡す。出力ファイルは版・SHA-256 付きで `orchestrator/artifact_manifest.json` に記録。
7. 差し戻し時は該当案だけ描き直し、版（v2, v3）を上げる。上書きしない。

## 品質基準
- 案が 12 本ちょうど。差分表で 2 軸以上が他のどの案とも異なる（色違いだけの案は 0）。
- 全案が S-10 の基本外観 10 項目と 3 テーマ融合を満たす（チェック表 `variation_matrix.md` の末尾に ○× を記入）。
- シルエットだけ（白黒）で 12 案を区別できる。
- 全シートに側面・正面・上面・展開／収納が揃う。
- 各案の特徴 3 行が、他案との違い（どの軸が違うか）を 1 文で言い切れている。
- 長銃身・可動装甲・透明な内部鑑賞窓の位置が、全案で図面上に示されている。
- 手持ちサイズの縮尺（人の手との比較図）が各シートに 1 つある。
- 既存の武器・ゲーム・企業の意匠に似ていない（目視確認の結果を記録）。

## 禁止事項
- 実用兵器の製造設計・機能する発射／給弾機構・弾薬の製造構造・弾道計算・実用照準の描写（S-01）。内部は装飾。
- 既存 3D 武器・既存作品・実在メーカーのデザインのトレース／模倣。
- 追加 API 予算 0 USD を超える有料画像サービス・有料素材の利用、認証制限の回避、鍵や認証情報の保存、根拠のない主張（S-02）。
- 色だけ変えた案の水増し。D3（ユーザー承認）前に採用案を確定扱いにすること。

## 検証方法
- `design/concepts/variation_matrix.md` の自己点検表と、`validation/` の成果物存在・命名検査（あれば）で枚数 12 とファイル名（英数字とアンダースコア）を確認。
- 12 案を並べた `overview_12.png` を目視し、似ている組を `reviews/concept_review.md` に記録。結果は Critical/High/Medium/Low の重要度付き。

## 失敗時の対処
- 案が似通う → 差分表で一致した軸を特定し、シルエットか変形方式から作り直す（配色では逃げない）。
- 生成画像が破綻（パネル線が崩れる等）→ 線画を先に確定し、素材は後から指定する。
- 画像生成の利用枠切れ → 待つか手描き線画で続行し、生成を課金で解決しない。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- `documentation/MASTER_SPEC.md`（S-01, S-09, S-10）、`documentation/skill_template.md`
- 隣接 Skill: `axiom-art-direction`, `axiom-cmf-design`, `axiom-industrial-design`
- 環境前提: Blender 5.3.0 / Unity 2022.3.22f1（実測は `documentation/environment_report.md`）
