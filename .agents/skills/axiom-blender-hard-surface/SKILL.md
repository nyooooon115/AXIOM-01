---
name: axiom-blender-hard-surface
description: Hard-surface modelling flow for the AXIOM-01 railgun-style prop in Blender - blockout to detail, bevels, panel gaps with thickness, moving armour as separate objects, per-region triangle budget. ハードサーフェス、外装パネル、ベベル、分割線、可動装甲、三角面予算。
---

# Blender Hard Surface（ハードサーフェス造形）

担当部門: 3D 制作部門 ／ 主担当 AI: Claude Code ／ 関連要件: S-10, S-11, S-12, S-18

## 使用条件
- 外装・装甲・内部装飾メカ・可動外装・銃身・マガジン小道具を Blender で作る／直すとき。
- UV・マテリアル・アニメ設定だけの作業では読まなくてよい（それぞれ別 Skill）。

## 必要な知識
- 座標: 単位メートル、+X = 銃口側（前）、+Z = 上、+Y = 左、原点 = グリップ付け根の中心（MASTER_SPEC 末尾）。
- 外観: WHITE TITANIUM × INDUSTRIAL PROTOTYPE × BLACK GOLD、長銃身、変形型外装、透明な内部鑑賞窓、新品状態（S-10）。
- 三角面予算（Ultra 合計 600,000 以下、S-11）: 外装・装甲 140,000／内部装飾メカ 130,000／可動外装 85,000／長銃身・排熱装飾 65,000／ホログラムスコープ 45,000／配線・細部 40,000／マガジン 30,000／弾薬鑑賞 25,000／ディスプレイ 15,000／予備 25,000。60 万を使い切る必要はない。
- 内部機構は**架空の装飾造形**。機能する構造を設計しない（S-01 対象外）。
- 修飾子の定番: Mirror／Bevel／Weighted Normal／Smooth by Angle／Boolean（Exact か Manifold）。詳細はローカル Skill `blender-hardsurface-modeling`。

## 実行手順
1. 入力: D7 で固定されたデザイン資料（`design/`）。出力: `blender/axiom01_blockout.blend`（低密度、各区分の予算の 10% 以下）。
2. ブロックアウト: 大きなシルエット（長銃身・本体・グリップ・可動外装の領域）だけを作り、12 方向レンダー（`render/` か `validation/` 下）でシルエットを確認。
3. 区分ごとにコレクションを分ける: `ARMOR` `INTERNAL` `MOVING` `BARREL` `SCOPE` `DETAIL` `MAG` `AMMO` `DISPLAY`。1 区分 = 1 コレクション、予算超過はコレクション単位で検出する。
4. 詳細化: 平面一辺倒にせず曲面（円筒・大 R の面取り）と平面を混ぜる。パネル分割は Boolean の切り溝ではなく、**厚みのあるパネル + 見える奥行きの隙間**にする（隙間は幅 1〜2 mm・深さ 2 mm 以上を目安、数値は試作で調整）。
5. ベベル: 大きい面は Bevel 修飾子（2 セグメント）、細部は 1 セグメント。Bevel の幅は部位ごとに統一し、細部密度を揃える（S-12）。
6. 法線: Weighted Normal + Smooth by Angle（または同等）。シェーディング破綻は面取り追加ではなく法線で直す。
7. 可動外装（装甲展開・冷却フィン・マガジン等）は**独立オブジェクト**にし、回転・移動の支点に原点（ピボット）を置く。親子関係は `animations/` の命名規則に合わせる。
8. 修飾子の Apply は区分ごとに三角形数を測ってから行い、Apply 前の .blend を別名で残す。
9. 近接鑑賞カメラ（外装接写・内部接写）で確認し、プリミティブの寄せ集めに見える箇所（箱＋円柱だけ）に刻印・段差・ボルト座などを足す。

## 品質基準
- 区分ごとの三角面が S-11 の上限以下、全体が 600,000 以下。
- 視点 12 方向以上で、隙間・パネル厚みが見える（目視）。
- プリミティブの寄せ集めに見えない（接写 3 方向で目視、`reviews/` に画像と所見）。
- 可動外装が個別オブジェクトで、ピボットが支点にある。
- スケール適用済み（scale = 1,1,1）、回転 0 または意図した値。

## 禁止事項
- 実在兵器の寸法・構造の再現、実用兵器としての製造設計、動く給弾・発射機構、弾道・照準の実用機能（S-01）。内部はすべて架空の装飾。
- 既存の 3D 武器モデルの流用・改変（S-01 新規性）。
- 有料素材・有料アセットの使用、追加費用の発生（S-02: 0 USD）。
- 未実行の検証を成功と書くこと、秘密情報・API キーの記録、ユーザーの既存ファイルの上書き（S-02）。
- 2 人の AI が同じ .blend を同時に編集すること（S-06）。

## 検証方法
- 構造・数値: ローカル Skill `blender-qa-kit` の `bqa.ps1`（`~/.claude/skills/blender-qa-kit/scripts/bqa.ps1`）で snapshot と meshqa を実行。区分別三角面を JSON に出力し `validation/` に保存。
- 目視: 12 方向レンダー + 接写。画像は `validation/renders/` 想定（作成予定）。
- 成果物の版と SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 失敗時の対処
- 三角面超過 → 隠れ面削除・円筒セグメント削減・不要なベベル削減（`axiom-mesh-topology`）。
- 面取りが汚い／黒ずむ → スケール未適用か法線未整備。適用後に Weighted Normal をやり直す。
- Boolean が壊れる → Exact を試し、だめなら手で切り溝を作る。
- 3 回直らなければ総監督（Claude）へ。

## 参考資料
- Blender Manual（docs.blender.org）の Bevel／Weighted Normal／Boolean 修飾子の項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `blender-hardsurface-modeling`、`precision-modeling`、`blender-qa-kit`。
- `documentation/MASTER_SPEC.md` S-10〜S-12。
