---
name: axiom-modular-avatar
description: Use when packaging AXIOM-01 as a non-destructive Modular Avatar 1.18.7 install, with per-quality-tier prefabs and AX01/ parameter prefix. 非破壊導入、MA、Merge Animator、Menu Installer、品質別 Prefab。
---

# Modular Avatar（モジュラーアバター導入）

担当部門: Unity 統合部門 ／ 主担当 AI: GPT・Gemini ／ 関連要件: S-21, S-22, S-18

## 使用条件
- AXIOM-01 をアバターへ非破壊で入れる Prefab 構成を作る・直すとき。
- Animator の中身の設計は `axiom-vrchat-avatar-sdk`、Setup Manager の画面は `axiom-unity-editor`。

## 必要な知識
- 検証済み: Modular Avatar 1.18.7／NDMF 1.14.8／Avatar Optimizer 1.9.18／VRCFury 1.1429.0。**MA と VRCFury を同じ機能で混在させない**（このプロジェクトは MA を採用）。
- MA は NDMF でビルド時にコンポーネントを元アバターへ統合する。元のアバター Prefab は変更されない。
- 使うコンポーネント: Merge Animator（FX を結合）／Parameters（パラメーター追加・名前変更）／Menu Installer + Menu Item（メニュー追加）／Bone Proxy（背中・腰・手のボーンへ配置）／Merge Armature（必要時）／Object Toggle・Material Setter（品質切替）。
- 品質別三角面上限（S-11）: Ultra ≤ 600,000／High ≤ 300,000／Optimized ≤ 100,000／Lightweight ≤ 50,000。すべて PCVR 専用。
- 同期 64 bit 目標（S-22）。接頭辞は `AX01/`。

## 実行手順
1. Prefab 階層（出力 `unity/Prefabs/`）:
   - `AXIOM01_Ultra.prefab` / `AXIOM01_High.prefab` / `AXIOM01_Optimized.prefab` / `AXIOM01_Lightweight.prefab`。各 Prefab が自分の層のメッシュだけを持つ。
   - 共通部（Animator・メニュー・Audio）は `AXIOM01_Common.prefab` として別にし、各品質 Prefab から参照。
2. 各品質 Prefab のルートに MA の Merge Animator（FX、Layer Type = FX、Path Mode = Relative）・Parameters・Menu Installer を付ける。
3. 装着: Bone Proxy で手（本体）・背中（収納）・腰（マガジンホルダー）へ。装着位置調整値は Setup Manager からオフセットとして保存。
4. パラメーター名は Parameters コンポーネントで `AX01/` 接頭辞を付け、既存アバターと衝突する場合は MA の自動リネームを使わず手動で表に記録（`unity/docs/parameters.csv`）。
5. **使わない品質の Prefab はアバターに入れない**（Setup Manager が選んだ 1 つだけを追加。非表示で同梱しない、S-22）。
6. アンインストール = 追加した Prefab（と Common）を削除するだけで元に戻ること。元アバターに何も書き込まない。
7. NDMF のプレビュー／ビルドを一時プロジェクト（`%TEMP%\cl_ax01`）で実行し、結果を `validation/out/ma_build_*.json` に保存。

## 品質基準
- 元アバターのヒエラルキー・コンポーネントの差分 0（導入→削除後）。
- 導入後のビルドで MA/NDMF エラー 0。
- 選んだ品質の三角面が上限以内、他の品質のメッシュがビルド結果に 0 個。
- パラメーター名の衝突 0、すべて `AX01/` 始まり。
- Material スロット ≤ 16、Renderer ≤ 20（S-22、Ultra 基準）。

## 禁止事項
- 元アバターのコントローラー・メニュー・パラメーターアセットを直接編集しない（S-02-7）。
- 実用兵器の設計・機能する発射／給弾・弾道計算・実用照準・ターゲットロックを入れない（S-01）。
- 追加費用 0 USD、有料プラグイン・有料素材禁止、認証情報を入れない、検証せずに成功と書かない、外部サービスへの新権限はユーザー承認（S-02）。
- MA 以外のツールで同じ機能を二重に導入しない（VRCFury との重複）。
- 全品質を 1 つのアバターに同梱して非表示にしない。

## 検証方法
- 一時プロジェクトでテスト用アバターに導入 → `validation/unity_batch.ps1` で三角面・Renderer・マテリアルスロット・同期 bit を JSON 出力。
- 導入前後のヒエラルキー差分を `validation/diff_hierarchy.py` で比較（導入前後同一なら pass）。
- Gesture Manager 3.9.9 でメニュー・遷移を目視。実機は「未検証」と書く。

## 失敗時の対処
- メニューが出ない → Menu Installer が親 Menu を指しているか、メニューの 8 個上限を超えていないか確認。
- アニメが動かない → Merge Animator の Path Mode と Write Defaults、レイヤー重み。
- パラメーター衝突 → `AX01/` 接頭辞を確認。3 回直らなければ総監督へ。

## 参考資料
- Modular Avatar: https://modular-avatar.nadena.dev/docs/intro
- `documentation/MASTER_SPEC.md` S-11, S-21, S-22
- ローカルスキル: vrchat-avatar-engineering, unity-vrchat-validation
- 品質切替の検証は 4 品質すべてで行い、1 つでも未実施なら「一部未検証」と書く。
