# environment_report.md — Phase 0 環境調査・ベンチマーク

- 実測日: 2026-12-04（JST）／実施: Claude（総監督）
- 凡例: **実測** = この日に実際に動かして得た値／**確認** = 公式資料やコマンド表示で確かめた事実／**未検証** = まだ動かしていない（成功とは書かない）
- 同じベンチマーク（`colab/scripts/bench_blender.py`、640×360・Cycles 32 サンプル）をローカルと Colab の両方で実行。

## 1. 計算環境（実測）
| 項目 | ローカル PC | Google Colab（今回割り当てられた環境） |
|---|---|---|
| CPU | Intel Core i7-9750H 2.60 GHz | Intel Xeon 2.20 GHz |
| コア | 6 コア / 12 スレッド | 2 vCPU |
| RAM | 15.9 GB（空き 3.6 GB。Antigravity・Codex などが常駐） | 12 GB（空き 約 11 GB） |
| GPU / VRAM | NVIDIA GTX 1050 / 3 GB（使用中 約 1 GB） | **なし**（21:49 に T4 を選んだが「GPU を使用するバックエンドは利用できません」と表示され、CPU で接続。リソース画面のコンピューティング ユニット残量は 999.99 だったので**残量不足ではない**。原因は画面に表示されず不明。再試行は未実施） |
| ストレージ | C: 1,906 GB（空き 826 GB） | /content 226 GB（空き 226 GB、**セッション終了で消える**） |
| 永続ストレージ | ローカルディスク | Google Drive（**未検証**：マウントにはユーザーの承認画面が必要） |
| 契約 | — | 画面表示は **Colab Pro+**。選択肢に CPU / T4 / L4 / G4 / A100 / H100 / TPU あり |
| セッション制限 | — | 公式 FAQ: 最長 12 時間・アイドルで切断・利用規約の禁止事項あり（**確認**）。Pro+ での実際の上限は**未検証** |
| Python | 3.13.13（Blender 同梱）／3.13.17（ClaudeTools） | 3.13.18 |

## 2. Blender ベンチマーク（実測）
| 検査 | ローカル（Blender 5.3.0, Windows） | Colab（Blender 5.3.0, Linux 公式 tar.xz） |
|---|---|---|
| 起動・bpy・シーン生成（62 オブジェクト） | 成功 0.37 秒 | 成功 0.44 秒 |
| EEVEE → PNG | 成功 5.0 秒 | 成功 82.9 秒（GPU なし。EGL エラー表示あり、画像は保存された）→ **Colab の CPU 環境では EEVEE を使わない** |
| Workbench → PNG | 成功 0.48 秒 | 成功 2.05 秒 |
| Cycles CPU → PNG | 成功 3.3 秒 | 成功 22.0 秒 |
| Cycles GPU → PNG | 成功 4.1 秒（OptiX、GTX 1050） | **失敗**（GPU なし。CUDA / HIP の初期化失敗と表示） |
| FBX 出力 | 成功 0.32 秒 | 成功 0.70 秒 |
| GLB 出力 | 成功 1.18 秒 | 成功 0.57 秒 |
| .blend 保存 | 成功 | 成功 |
| 追加の apt パッケージ | — | **不要だった**（何も入れずに起動・レンダリングできた） |

- ローカルの生データ: `validation/reports/bench_local.json`。Colab の値は画面出力からの転記: `validation/reports/bench_colab_observed.json`（Drive 未接続のためファイルは持ち出していない）。
- コンセプト試作 1 体（約 100 オブジェクト、Cycles 40 サンプル、1280×720 + 1600×520 + シルエット）: ローカル 48 秒（実測）。

## 3. 判断（Phase 0 の結論）
1. **Blender は 5.3.0 に統一**（候補だった 4.3.2 は不採用）。理由: ローカルの導入済み版が 5.3.0、Colab でも公式配布の 5.3.0 がそのまま動いた、5.x で保存した .blend は 4.3 で開けない。4.3.2 の配布ファイルも存在は確認済み。
2. **制作スクリプトはローカルと Colab で同一**。今回の Colab は GPU が取れず 2 vCPU だったため、**現時点ではローカル PC のほうが約 6.6 倍速い**（Cycles CPU）。したがって当面は「ローカルで反復、Colab は GPU が取れたときの高解像度レンダリング・ベイク用」とする。これは指示書の「メイン = Colab」からの運用上の調整なので、ユーザーに報告する。
3. GPU が取れない場合は指示どおり CPU の低解像度試作に切り替える（Colab では Workbench か Cycles CPU）。
4. Unity は Colab で動かさない（下記 5）。

## 4. 各 AI の公式連携方法（確認・実測）
| AI | 使える方法 | 状態 |
|---|---|---|
| Claude | Claude Code（このセッション、Fable 5.2）＋サブエージェント（Opus / Sonnet / Haiku を指定可） | **実測**：Sonnet 4 体（Skills・Notebook）、Opus 4 体（コンセプト造形）を実行 |
| GPT・Codex | Codex CLI 0.172.0（`codex exec`、ChatGPT 契約でログイン済み＝サブスク枠） | **実測**：成功（`design/reviews/gpt_D0_brand_hud_v2.md`、モデル表示 gpt-6.2-astra）。**注意**：読み取り専用サンドボックスからは、このアプリが作ったフォルダーの中身を読めなかった（アクセス拒否）。資料は依頼文に本文を入れて渡す。1 回目（v1）は資料を読めないままの暫定回答として保管 |
| Gemini | Antigravity CLI `agy` 1.5.10（`agy --print`、Gemini 4 系モデルの一覧取得に成功） | **実測**：成功（`design/reviews/gemini_D0_art_direction_v1.md`、305 秒）。リポジトリ内の PNG を開いて内容を正しく説明できることも実測（64 秒）→ 画像を見ての採点を依頼できる。**注意**：2 MB の比較シート（1920×1840）は開けず、出力が空になった（`read_file` の許可が要るというエラー、2 回再現）。1 MB 以下に分けた画像なら開けた（196 KB の PNG 1 枚で 102 秒。200 KB 前後の画像 3 枚を使った D2 の採点は 436 秒で成功） |
| Gemini CLI | 0.68.0 が入っているが認証方式が **API キー** | **使用しない**（API 課金の恐れ。0 USD ルール） |
| Colab | ブラウザー操作（今回）。公式の「Colab MCP サーバー」「Colab API」「Colab 内の Antigravity CLI」が案内されている | MCP / API は**未検証**（新しい権限付与になるのでユーザー承認後） |
| GitHub | `gh` CLI（ログイン済み、repo 権限）／GitHub コネクター | **実測**：非公開リポジトリの作成と push（結果は progress.json） |
| Codex Cloud・Antigravity Remote Agents | GitHub リポジトリ経由 | **未検証**（リポジトリ接続の権限付与が必要＝ユーザー承認後） |

**Skills の公式形式（確認）**: Claude Code = `.claude/skills/<name>/SKILL.md`／Codex = リポジトリの `.agents/skills/`／Antigravity = ワークスペースの `.agents/skills/`。いずれも `name` と `description` を持つ `SKILL.md`。本リポジトリは `.claude/skills` を正本、`.agents/skills` を同一コピーにする。
出典: [Codex Agent Skills](https://developers.openai.com/codex/skills)、[Antigravity Agent skills](https://antigravity.google/docs/skills)、[Colab FAQ](https://research.google.com/colaboratory/faq.html)

## 5. Unity・VRChat SDK
| 項目 | 結果 |
|---|---|
| ローカルの Unity | 2022.3.22f1 と 6000.6.0f1 が導入済み（**確認**）。VRChat 用は 2022.3.22f1 |
| VRChat SDK（既存プロジェクト OKINTAMA の構成、読み取りのみ） | Base 3.10.5／Avatars 3.10.5／Modular Avatar 1.18.7／NDMF 1.14.8／lilToon 2.3.4／Avatar Optimizer 1.9.18／VRCFury 1.1429.0／Gesture Manager 3.9.9／AudioLink 3.1.2（**確認**） |
| Colab での Unity | **使わない**。VRChat SDK は Windows の Unity 2022.3.22f1 と VCC を前提にしており、Colab（Linux・一時環境）ではライセンス認証と SDK の動作を保証できない。Unity 作業はローカル PC の一時プロジェクト（`%TEMP%` 配下）で行う |
| AXIOM-01 用の Unity 試験プロジェクト | **未検証**（Phase 12 で作成） |

## 6. 追加課金
- 有料 API・追加クレジット・有料素材・有料 VM: **0 USD**（`orchestrator/budget.json`）。
- 使ったのは契約済みの枠だけ: Claude（このアプリ）、ChatGPT（Codex CLI）、Google AI プラン（Antigravity CLI、Colab Pro+ の CPU ランタイム約 10 分）。
- Tripo3D（3D 生成 MCP、クレジット制）は使用していない。

## 7. 未検証の一覧
Colab の GPU（T4 など）でのレンダリング／Google Drive への保存／Colab での Notebook 10 本の実行／Colab MCP・API 連携／Codex Cloud・Antigravity Remote Agents／AXIOM-01 用 Unity 試験プロジェクト／PCVR 実機。
