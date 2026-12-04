# AXIOM-01 Colab ガイド

Google Colab で制作を進めるための 10 本のノートブックと共通スクリプトです。
ノートブックは「呼ぶだけ」で、実際の処理はリポジトリ内のスクリプトにあります。

## 実行する順番

1. `setup.ipynb`（最初に 1 回。切断後のリポジトリ再取得もここ）
2. `benchmark.ipynb` → `design_preview.ipynb` → `build.ipynb` → `materials.ipynb` → `bake.ipynb` → `render.ipynb` → `validate.ipynb` → `export.ipynb`
3. 切断された・出力が無事か不安なとき: `resume.ipynb`

どのノートブックも最初の「セッション復元」セルで Blender 5.3.0・リポジトリ・保存先を自動で整えるため、単独で実行できます（リポジトリが /content に無いときだけ、先に setup.ipynb が必要です）。

## ノートブック一覧

| ノートブック | 用途 |
|---|---|
| setup | リポジトリ取得（zip か GitHub トークン）、Drive 接続（任意）、Blender 導入、性能表示 |
| benchmark | Blender・レンダー・FBX が動くかの測定 |
| design_preview | 全コンセプト案の低解像度プレビュー（hero / side） |
| build | モデル生成 |
| materials | マテリアル設定 |
| bake | テクスチャのベイク |
| render | 多方向レンダリング |
| validate | 自動検査（verdict を表示） |
| export | FBX 書き出し |
| resume | 切断後の復元と、保存済みファイルの SHA-256 再確認 |

## 保存先

- Drive をつなぐ（ダイアログはご自身で許可）: `/content/drive/MyDrive/AXIOM-01/out`
- つながない場合: `/content/axiom_out`（切断で消えます。警告が表示されます）
- 保存したファイルは SHA-256 つきで `manifest_colab.json` に記録されます。Git 側の `orchestrator/artifact_manifest.json` は総監督があとで更新します。

## リポジトリの取得（非公開リポジトリ）

1. すでに `/content/AXIOM-01` がある: 何もしません。
2. zip を `/content` にアップロード（左のフォルダ画面、または setup のダイアログ）。
3. Colab の「シークレット」に `GITHUB_TOKEN` を登録し、ノートブックからのアクセスを許可。トークンは表示も保存もされません。

## 確認できていること / できていないこと

ローカル（Windows）で確認済み:
- ノートブックの JSON 構造・メタデータ・出力が空であること・全コードセルの構文（`validation/check_notebooks.py`、結果は `validation/reports/notebooks_check.json`）
- 共通スクリプト `scripts/axiom_colab.py` の Colab 以外の部分（SHA-256、記録、再確認、zip 展開、未実装ステージの扱い）の自己テスト

**Colab ではまだ一度も実行していません（未検証）**:
- Blender 5.3.0 のダウンロード・展開・起動、および apt パッケージ一覧が十分か
- Drive 接続、シークレットからのトークン取得と clone
- 各ステージのスクリプトへ渡す引数（`--out` など）が、実際のスクリプトと合うか
- GPU / CPU 自動切り替えの動作（`--device` `--quality` は bake と render の仮の取り決め）
- 画像表示や所要時間

再生成: `python colab/scripts/make_notebooks.py`
