---
name: axiom-animation-rigging
description: Decorative animation and transform rigging for AXIOM-01 - armour opening, cooling fins, recoil-like body motion, magazine in/out look, stow-to-back and particle dissolve; charge 3 s, cooling 8 s; naming, FBX export, interpenetration checks. 装飾アニメーション、可動外装、冷却、格納、リグ、FBX。
---

# Animation and Rigging（装飾アニメーションとリグ）

担当部門: 3D 制作部門 ／ 主担当 AI: Claude Code ／ 関連要件: S-15, S-17, S-18, S-22, S-25

## 使用条件
- 可動外装・冷却部品・マガジン・格納変形のアニメーションを作る、FBX で渡すとき。
- Animator や Expression Menu の組み立ては Unity 統合部門の担当（本 Skill は素材側まで）。

## 必要な知識
- すべて**見た目だけの装飾アニメ**。実際の発射・給弾・弾道の機構を動かさない（S-01）。
- 対象演出（S-15, S-17, S-18）: 装甲の展開、排熱フィン、回転する冷却部品、反動風の本体アニメ、マガジンの着脱風・腰部収納、背中への自動変形収納、分解・粒子化。
- 時間: チャージ **3 秒**、冷却 **8 秒**（S-15）。ポーズは 30 fps で 90 フレーム（チャージ）／240 フレーム（冷却）が目安。
- 反動風は**本体だけ**が動く。プレイヤーの視点（カメラ・ヘッド）を揺らさない（S-15）。ボーン・親子にヘッドを含めない。
- 同期 64 bit 以内（S-22）。アニメは共通 Animator 状態で動かす。ここでは bit を増やす提案を最小にする。
- 座標: +X = 前、+Z = 上、+Y = 左、原点 = グリップ付け根。FBX は Y-up、-Z forward へ変換（Prefab 根元で向きを確定）。
- 自由な物理動作は保証しない（S-18）。Animator と Constraint による仮想的な持ち替えで表現。

## 実行手順
1. 入力: 可動外装が独立オブジェクト＋ピボット済みの .blend（`axiom-blender-hard-surface`）。出力: `animations/axiom01_<clip>.fbx` と `animations/clips.json`（クリップ名・フレーム範囲・FPS）。
2. 階層はフラットに近づける。ルート `AX_Root`（原点）→ `AX_Body`、`AX_Armor_<部位>_<L|R>`、`AX_Fin_<番号>`、`AX_Mag`、`AX_Holster` など。名前は英数字とアンダースコア。
3. 変形は原則**オブジェクトのトランスフォーム**（ボーン不要）。曲がる必要がある部位だけ最小のボーンを使う。ボーンは Deform のみ、リーフボーンなし。
4. クリップ: `Idle`、`Charge`（90f）、`Fire_Visual`（反動風）、`Cooling`（240f）、`ArmorOpen`、`ArmorClose`、`StowToBack`、`Dissolve`、`MagIn`、`MagOut`、`Overdrive`。フレーム数・長さは実測で調整。
5. 冷却の回転部品は無限ループのクリップにせず、Unity の速度パラメータで調整できる形（Y 軸回転など単純な動き）にする。
6. 干渉確認: 各クリップの全フレーム（または 5 フレームごと）でバウンディング／メッシュ交差を検査し、可動部同士・本体との貫通を数える。
7. FBX 書き出し: `blender/scripts/` のヘッドレススクリプト（`axiom-blender-python`）。Forward -Z、Up Y、Apply Scalings = FBX All、リーフボーンなし、Deform のみ。ローカル Skill `fbx-unity-handoff` のプリセットに従う。
8. 書き出し後に FBX を再読み込みし、オブジェクト名・数・キー数が元と一致するか確認。
9. 版・SHA-256 を `orchestrator/artifact_manifest.json` に記録。

## 品質基準
- チャージ 3.0 秒（±0.1 秒）、冷却 8.0 秒（±0.1 秒）。
- 全クリップで可動部の視覚的貫通 0（許容は接触 0.5 mm 未満、要調整）。
- 反動風でヘッド・カメラ関連のトランスフォームが動かない。
- 命名が規則どおり、ピボットが支点、スケール 1。
- 初期ポーズ（収納／展開）と Idle の終端が一致し、ループで跳ばない。

## 禁止事項
- 実用兵器の機能（発射・装填・弾道）を実現する機構設計・動作（S-01）。内部メカは架空の装飾。
- 既存の武器モデル・アニメの流用（S-01）。
- 有料アセット・有料ツールの使用、追加費用（S-02: 0 USD）。
- 未検証を成功と書く、ユーザー既存ファイルの上書き、秘密情報の記録（S-02）。
- プレイヤー視点を揺らす動き、強い点滅を伴う演出の強制（S-15, S-16 閃光軽減）。

## 検証方法
- 交差・貫通: ローカル Skill `blender-qa-kit`（`bqa.ps1`）の交差検査をフレームごとに実行し、JSON を `validation/` に保存。
- 目視: 全クリップのスロー再生動画またはコンタクトシート（4 方向）を `validation/renders/` に。
- FBX 往復: `fbx-unity-handoff` の round-trip check。Unity 上の向きは Unity 側で確認（未実施は「未検証」）。

## 失敗時の対処
- Unity で向きが 90° 回る → Apply Transform／軸設定を確認し、Prefab 根元で補正。
- 貫通する → ピボット位置か可動角を調整。それでも無理ならデザインの余白を総監督へ相談。
- クリップが分かれて入らない → `clips.json` のフレーム範囲を見直し、NLA ではなく Action 別に書き出す。
- 3 回直らなければ総監督へ。

## 参考資料
- Blender Manual（docs.blender.org）の Animation／Actions／FBX Export の項（URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `blender-character-rigging`、`blender-export-pipelines`、`fbx-unity-handoff`。
- `documentation/MASTER_SPEC.md` S-15、S-17、S-18。
