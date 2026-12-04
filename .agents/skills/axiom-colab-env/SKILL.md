---
name: axiom-colab-env
description: Use when running or writing Colab notebooks for PROJECT AXIOM-01 (Blender headless on Colab, Drive saves, resume after disconnect, CPU fallback). Colab、ノートブック、切断、Drive 保存、GPU なし。
---

# Colab Environment Management（Colab 環境管理）

担当部門: 技術開発部門 ／ 主担当 AI: GPT・Codex ／ 関連要件: S-04, S-05, S-23, S-02

## 使用条件
- `colab/` の Notebook を作る・直す・実行するとき。Blender をクラウドで動かすとき。
- Unity が必要な作業は読まなくてよい（Unity は Colab では動かさない。ローカル PC を使う、S-04）。

## 必要な知識
- **Colab は永続サーバーではない**。切断・GPU の割当変更・ストレージ初期化が前提（S-04）。公式 FAQ: ノートブックは最長 12 時間、アイドルで切断、暗号通貨マイニング等は禁止（確認済み）。
- Notebook は 10 本（S-23）: `setup` `benchmark` `design_preview` `build` `materials` `bake` `render` `validate` `export` `resume`（各 `colab/<名前>.ipynb`）。
- Notebook は**共通のヘッドレススクリプトを呼ぶだけ**。ロジックは `blender/scripts/`・`validation/`・`orchestrator/tools/` に置き、ローカルでも同じものが動く（S-04）。
- Blender 公式 tarball（存在確認済み、約 388 MB）: `https://download.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz`。ローカル検証版も 5.3.0。
- Blender の版は初期候補 4.3.2 を実測で決める規定（S-04）。現状の検証済みは 5.3.0。決定は `documentation/environment_report.md`。
- GPU 割当は保証されない。Cycles GPU の可否は `benchmark` で実測（S-05）。

## 実行手順
1. `setup.ipynb`: Drive をマウント → 作業ルート `/content/axiom01`（揮発）と Drive `AXIOM-01/`（永続）を決定 → リポジトリを clone → Blender tarball を取得し展開 → `blender --version` が 5.3.0 であることを確認し `colab_state.json` に書く。
2. tarball 取得後に `sha256sum` を `documentation/dependency_log.md` に記録（公式の値と照合できるなら照合、できなければ「未検証」）。
3. `benchmark.ipynb`: CPU 名・コア数・RAM・GPU・VRAM・空き容量・EEVEE／Cycles CPU／GPU の短時間テストを実測し `documentation/environment_report.md` に追記（数値は実測のみ）。
4. 各ノートブックは「入力を Drive から読む → 短い単位で処理 → **処理ごとに Drive へ保存** → `colab_state.json` に完了ステップを書く」。1 回の実行は 30 分以内を目安（要確認：実測で調整）。
5. `resume.ipynb`: `colab_state.json` を読み、未完了ステップから再開。途中ファイルは再生成可能にしておく。
6. GPU なし／割当が途中で変わった場合: CPU にフォールバックし、レンダーを低解像度（512〜1024）・サンプル少で実行して試作確認。最終だけ高解像度（ローカル GPU か GPU 割当時）。
7. 成果物は Drive、GitHub にはパス・版・SHA-256 を `orchestrator/artifact_manifest.json` へ（`axiom-git-assets`）。実行ログは `orchestrator/execution_logs/`。
8. セッション終了前に、未保存ファイルがないことを確認してから切断。

## 品質基準
- 各 Notebook を「全セルを再実行」して、完了済みステップを検出してスキップし、結果が変わらない（冪等）。
- 切断を模擬（ランタイム再起動）→ `resume` で 1 ステップ以内の損失で再開できる。
- Notebook 内に実装ロジックが 50 行を超えて直書きされていない（スクリプトを呼ぶだけ）。
- 秘密情報がセル・出力に 0 件（出力をクリアして commit）。

## 禁止事項
- コンピューティングユニット・Colab Pro・Google Cloud 有料 VM を買わない／起動しない（S-02、0 USD）。
- Colab の利用規約・使用上限を回避しない（複数アカウントでの回避、キープアライブ細工など）。禁止用途（マイニング等）をしない。
- API キー・トークンを Notebook・出力・Drive 共有設定に入れない。Drive の共有範囲を勝手に広げない（新権限はユーザー承認）。
- 実用兵器の設計・機能する発射／給弾機構・弾道計算を Notebook で計算・生成しない（S-01）。
- 実行していない処理を成功と書かない。ユーザーの既存 Drive ファイルを上書きしない。
- 揮発領域（`/content`）だけに成果物を置いたまま終了しない。

## 検証方法
- `validation/check_notebooks.py`: 10 本の存在、出力セルが空、シークレット様文字列なし、`blender` 呼び出しがスクリプト経由であることを検査 → `validation/out/notebooks_check.json`。
- Colab 上の実行結果は `orchestrator/execution_logs/colab_<日時>.log`。実行していないノートブックは「未検証」。
- Blender 起動・EEVEE・Cycles・PNG・FBX 出力は `benchmark` の実測で確認（S-05）。

## 失敗時の対処
- 切断／GPU 変わった → `resume` を実行、GPU 前提のステップは CPU 低解像度で。
- ストレージ初期化 → Drive から再取得、`setup` を再実行。
- tarball の取得失敗 → URL とサイズ（約 388 MB）を再確認、別の公式ミラーは使わず総監督へ。3 回直らなければ総監督へ。

## 参考資料
- Colab FAQ: https://research.google.com/colaboratory/faq.html
- Blender 5.3.0 Linux 版: https://download.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz （存在確認済み）
- `documentation/MASTER_SPEC.md` S-04, S-05, S-23
- ローカルスキル: blender-core, blender-qa-kit
