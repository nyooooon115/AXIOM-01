---
name: axiom-blender-python
description: Headless Blender Python (bpy) scripts for AXIOM-01 that run identically on the local Windows PC (Blender 5.3.0) and Google Colab (Linux). Deterministic, JSON output, arguments after "--". ヘッドレス Blender、bpy スクリプト、自動化、Colab。
---

# Blender Python API（ヘッドレス自動化）

担当部門: 技術開発部門 ／ 主担当 AI: GPT・Codex（Claude Code も使用） ／ 関連要件: S-04, S-06, S-23, S-25

## 使用条件
- `blender/scripts/` のスクリプトを書く・直す・実行するとき、Colab Notebook から呼ぶ処理を作るとき。
- 手作業の GUI 操作で足りる単発作業では読まなくてよい。

## 必要な知識
- ローカル実測環境: Blender 5.3.0（Python 3.13、Steam 版 Windows）。EEVEE のエンジン ID は `"BLENDER_EEVEE"`。Cycles は CPU と GTX 1050 3 GB（OptiX/CUDA）で動作確認済み。FBX・GLB のヘッドレス出力も確認済み。
- Colab は Linux の tarball 版 Blender。版は Phase 0 の実測で決める（`documentation/environment_report.md`、S-04）。**版差を前提に書く**。
- 5.3 では `Material.use_nodes` が DeprecationWarning（6.0 で削除予定）。新規コードはなるべく依存を 1 か所にまとめる。
- Notebook はスクリプトを呼ぶだけ。制作ロジックは `blender/scripts/` に置く（S-04）。
- 同じ .blend を複数 AI が同時に編集しない（S-06）。

## 実行手順
1. 実行形式（ローカル・Colab 共通）: `blender -b <in.blend> --factory-startup --python-exit-code 1 -P <script.py> -- --out <dir> --seed 0`。
2. Blender の探し方: Windows は `C:\Program Files (x86)\Steam\steamapps\common\Blender\*\` を降順探索、Colab は `PATH` か展開先。ハードコードしない。
3. スクリプト冒頭に `argv = sys.argv[sys.argv.index("--")+1:]` で自前引数を解析（`--` が無い場合も落ちない）。
4. 公開関数は `run(**kw) -> dict`。最後に結果を JSON で `--out` 配下へ保存し、標準出力にも 1 行 JSON を出す。キー: `ok` `blender_version` `script` `inputs` `outputs` `counts` `errors`。
5. データ API を使う（`bpy.data.objects.new`、`bmesh`、`mesh.from_pydata` など）。`bpy.ops` は UI 文脈が要るもの（`ops.object.mode_set` 等）を避け、どうしても要るときは `bpy.context.temp_override` を使う。
6. 決定性: 乱数は `random.Random(seed)`、反復順は名前でソート、時刻・ホスト名を出力に埋め込まない。同じ入力で 2 回実行し、出力の SHA-256 が一致することを確かめる。
7. 保存は別名で（`<name>_vNNN.blend`）。入力 .blend を上書きしない。出力パスは `blender/`・`assets/`・`textures/` のいずれか（`artifact_manifest.json` に版とチェックサムを記録）。
8. Colab 固有（Drive のパス、GPU 設定）は Notebook 側で引数として渡す。スクリプトに書かない。
9. GPU が無い・小さい環境では `--device CPU` にフォールバックできるようにする（`axiom-uv-baking` 参照）。

## 品質基準
- 同一入力・同一 seed で出力 SHA-256 が一致（ローカル 2 回で確認）。
- 終了コード: 成功 0、失敗は非 0（`--python-exit-code 1`）。
- JSON が `ok`・`errors` を含み、パース可能。
- ローカルと Colab で同じ引数・同じスクリプトが動く（Colab 実行は未実施なら「未検証」と書く）。
- 絶対パス・ユーザー名・認証情報がスクリプトやログに入っていない。

## 禁止事項
- 実用兵器の製造設計、機能する発射・給弾機構、弾道計算、実用照準を作る処理（S-01）。内部機構は架空の装飾に限る。
- 追加 API 予算の消費、有料サービス・有料 VM の使用（S-02: 0 USD）。認証制限・利用上限の回避（S-02）。
- API キー・トークンをスクリプト・ログ・成果物に入れる（S-02, S-27）。
- 実行していない検証を成功と書く、ユーザーの既存ファイルを上書きする（S-02）。
- 2 つの AI が同じ .blend を同時に編集する（S-06）。
- 外部スクリプトを検査せずに実行する（S-02）。

## 検証方法
- ローカル: 上記 1. のコマンドを 2 回実行し、`validation/` の JSON と出力ハッシュを比較。
- 構造チェックはローカル Skill `blender-qa-kit`（`bqa.ps1`）の snapshot/compare で前後比較。
- Colab: `colab/` の validate Notebook 経由。結果は JSON を Drive に保存し、場所と SHA-256 を `orchestrator/artifact_manifest.json` へ。

## 失敗時の対処
- `ImportError`/属性エラー（版差）→ `bpy.app.version` で分岐、または 5.x 共通 API に統一。
- `RuntimeError: Operator ... poll() failed`（文脈不足）→ データ API に置き換える。無理なら `temp_override`。
- 引数が Blender に食われる → `--` の後ろに置いたか確認。
- 同じ入力でハッシュが違う → 反復順・乱数・時刻を洗い出す。
- 3 回直らなければ総監督へ。

## 参考資料
- Blender Python API ドキュメント（docs.blender.org の API リファレンス、URL は未取得のため資料名のみ）。
- ローカル検証済み Skill: `blender-core`、`blender-qa-kit`、`blender-export-pipelines`。
- `documentation/MASTER_SPEC.md` S-04、S-06、S-23、S-25。
