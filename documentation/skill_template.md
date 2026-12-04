# AXIOM-01 Skill の書式（全 AI 共通）

- 置き場所の正本: `.claude/skills/<name>/SKILL.md`（Claude Code）。`.agents/skills/<name>/SKILL.md` は `orchestrator/tools/sync_skills.py` が作る同一コピー（Codex・Antigravity が読む）。**コピー側を直接編集しない。**
- 1 Skill = 1 フォルダ = `SKILL.md` 1 枚（60〜120 行）。パスが長くなるので補助ファイルは置かず、スクリプトは `validation/`・`orchestrator/tools/`・`blender/scripts/` を指す。
- `name` はフォルダ名と同じ（英小文字・数字・ハイフン、`axiom-` で始める）。
- `description` は 1 行（英語の要約＋日本語のきっかけ語、500 文字以内）。AI はこの 1 行だけを見て読むかどうかを決める。
- 見出しは下の 8 節を**この順・この文字のまま**使う（`validation/check_skills.py` が検査する）。
- 数値・版・上限は「実測した値」か「公式資料で確認した値」だけ書く。確認できないものは `要確認` と書き、推測で埋めない。
- 参考資料は実在を確認したものだけ（URL は開いて確かめたもの。確かめられない場合は資料名だけ）。

```markdown
---
name: axiom-example-skill
description: One-line English summary of when to use this skill for PROJECT AXIOM-01. 日本語のきっかけ語（例：外装パネル、ベベル、分割線）。
---

# Example Skill（日本語名）

担当部門: <MASTER_SPEC S-03 の部門名> ／ 主担当 AI: <Claude | GPT・Codex | Gemini> ／ 関連要件: S-xx, S-yy

## 使用条件
- どんな作業のときに読むか。読まなくてよい場合。

## 必要な知識
- この案件で前提になる事実（版、上限、座標、命名）。

## 実行手順
1. 番号付きで、入力 → 作業 → 出力（リポジトリ内のパス）。

## 品質基準
- 合否が数値か目視項目で決まる形で書く。

## 禁止事項
- この案件で絶対にしないこと（S-01 対象外・S-02 を含む）。

## 検証方法
- どのスクリプト／どの画像で確かめるか。結果の置き場所。

## 失敗時の対処
- よくある失敗 → 原因 → 直し方。3 回直らなければ総監督へ。

## 参考資料
- 公式資料名（確認済み URL）／リポジトリ内の文書／ローカルの検証済みスキル名。
```
