---
name: axiom-unity-editor
description: Use when writing Editor-only C# for PROJECT AXIOM-01, especially the "AXIOM-01 Setup Manager" (S-21), or running Unity batch checks. Unity Editor 拡張、セットアップツール、プリセット、アンインストール、バッチモード。
---

# Unity Editor Development（Unity Editor 開発）

担当部門: 技術開発部門／Unity 統合部門 ／ 主担当 AI: GPT・Codex ／ 関連要件: S-21, S-22, S-04, S-02

## 使用条件
- `unity/` 配下の Editor 拡張（Setup Manager）を作る・直すとき、Unity をバッチで動かすとき。
- Blender だけの作業、Animator や Expression Menu の中身だけを作る作業では読まなくてよい（`axiom-vrchat-avatar-sdk` を読む）。

## 必要な知識
- 検証済みローカル環境: Unity 2022.3.22f1／VRChat SDK 3.10.5（com.vrchat.base + com.vrchat.avatars）／Modular Avatar 1.18.7／NDMF 1.14.8／lilToon 2.3.4／Avatar Optimizer 1.9.18／VRCFury 1.1429.0／Gesture Manager 3.9.9。
- **VRChat 内で動くのは標準アバター機能だけ**（Animator・Constraint・Particle・Shader・Audio）。アバターに任意のランタイム C# は載らない（S-21, S-22）。C# は制作時の Editor 専用。
- Setup Manager の機能範囲は S-21 の 17 項目（非破壊導入、アバター自動検出、サイズ調整、装着位置調整、マテリアル編集、カラー変更、ジェスチャー設定、VFX 設定、音響設定、アニメーションプレビュー、性能検査、パラメータ競合検査、SDK 互換性検査、品質別 Prefab 選択、プリセット、アンインストール、日英対応）。
- Unity 側へ渡る FBX は Y-up、-Z forward。Prefab の根元で向きを確定する（座標取り決め）。
- Unity は Colab で動かさない。ローカル PC で実行する。

## 実行手順
1. 置き場所を決める: `unity/Editor/AXIOM01/`（`AXIOM01.Editor.asmdef` で Editor プラットフォームのみ指定）。ランタイム側（Prefab・Animator・マテリアル）は `unity/Runtime/` ではなく **アセットだけ**にし、C# を含めない。
2. 1 クラス 1 ファイル（クラス名＝ファイル名）。シリアライズされる ScriptableObject（プリセット、設定）も同様。
3. メニューは `Tools > AXIOM-01 > Setup Manager`。画面文言は `unity/Editor/AXIOM01/Localization/ja.json`・`en.json` に分け、言語切替ボタンを置く。
4. 導入処理は Modular Avatar の Prefab を子として追加するだけにする（詳細は `axiom-modular-avatar`）。元アバターのコンポーネント・Animator・メニューを書き換えない。
5. プリセット保存・読み込みは `ScriptableObject` を `Assets/AXIOM-01_User/Presets/` に新規ファイルで保存。同名があれば連番で別名にし上書きしない。
6. アンインストールは AXIOM-01 の Prefab と自分が作ったユーザーデータだけ削除。実行前に確認ダイアログを出す。
7. バッチ検査（`validation/unity_batch.ps1`）: `%TEMP%\cl_ax01`（短い名前）に試験プロジェクトを作り、Linear 色空間（`m_ActiveColorSpace: 1`）で実行。出力は `validation/out/unity_<日時>.json`。
8. コンパイル確認後に `orchestrator/artifact_manifest.json` へ版と SHA-256 を記録し、`orchestrator/tasks.json` の検証結果を更新。

## 品質基準
- コンパイルエラー 0、警告は新規ゼロ。
- Editor 専用: `Assembly` 定義が Editor のみ、`#if UNITY_EDITOR` 漏れによるビルド失敗 0。
- 導入前後でユーザーのアバター側の既存コンポーネント数・ヒエラルキーが不変（差分 JSON で 0 件）。導入→アンインストールで元に戻る。
- 日英すべてのキーが両ファイルに存在（欠落 0）。
- アバターに C# スクリプトが 1 つも載っていない（MonoBehaviour 検査で 0）。

## 禁止事項
- ユーザーの本番 Unity プロジェクト・既存アバターを直接バッチ実行や書き換えの対象にしない（S-02-7）。試験は `%TEMP%` の一時プロジェクトのみ。
- バッチ Unity で `-logFile` を省略しない（自分専用パスを必ず指定）。自分が起動した PID 以外のプロセスを停止しない。`Unity Hub`・Licensing Client を止めない。
- EditorPrefs を変更したら必ず元に戻す。
- アバターに載せる任意のランタイム C# を作らない。
- 実用兵器の設計・機能する発射／給弾機構・弾道計算・実用照準を作らない。内部構造は架空の装飾とアニメーションに限る（S-01）。
- 追加費用 0 USD。有料アセット・有料 API を使わない。秘密情報を置かない。新しい外部権限はユーザー承認（S-02）。
- 日本語を含む `.cs` に PowerShell の `Get-Content`/`Set-Content` を使わない（UTF-8 BOM なしで明示読み書き）。

## 検証方法
- `validation/unity_batch.ps1` の JSON の `verdict` が `pass` であること。取れなかった項目は `未検証`。
- 差分検査: 導入前後のヒエラルキーを JSON で保存し `validation/diff_hierarchy.py` で比較（出力 `validation/out/diff_*.md`）。
- ローカルの検証済みスキル `unity-vrchat-validation`（`ClaudeSkillValidator`）の数え方と合わせる。
- 実機（VRChat 内）で確認できない項目は「未検証」と書く（S-02-6）。

## 失敗時の対処
- ドメインリロードが遅い・固まる → 新規シェーダーのインポートが原因のことが多い。一時プロジェクトで先にインポートしておく。
- 「missing script」→ 1 クラス 1 ファイル違反またはクラス名とファイル名の不一致。
- 他 AI が同じフォルダを編集中 → `orchestrator/tasks.json` の担当を確認し、待つ。3 回直らなければ総監督（Claude）へ。

## 参考資料
- Unity 2022.3 コマンドライン引数: https://docs.unity3d.com/2022.3/Documentation/Manual/CommandLineArguments.html
- Modular Avatar: https://modular-avatar.nadena.dev/docs/intro
- `documentation/MASTER_SPEC.md` S-21, S-22
- ローカルスキル: unity-vrchat-validation, fbx-unity-handoff
