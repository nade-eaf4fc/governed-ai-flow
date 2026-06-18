# Governed Task Workflow

このリポジトリでは、実作業タスクを governed task として扱います。
目的は、AI に作業させることだけではなく、判断根拠・受入条件・検証結果・実行ログをあとから追跡できる形で残すことです。

## Canonical Sources

- `governance/workflows/governed-task.md`: canonical workflow
- `governance/workflows/compatibility.md`: Codex / Claude / Gemini 互換プロトコル
- `governance/rules/active.md`: 現在有効なルール
- `.agents/skills/governed-task/SKILL.md`: Codex 用 repo skill

## Always-On Scope

実ファイルを変更する、成果物を生成する、外部へ提出する、または後で検証が必要な作業は、`tasks/YYYY-MM-DD-HHMM-slug/` に証跡を残します。

純粋な相談、説明、設計ブレインストーミング、単純な質問回答では task directory を作らなくてかまいません。

## PDCA Granularity

三権分立は PDCA サイクル単位で行います。
ユーザーから task が与えられたら、まず依頼をそのまま実行せず、Orchestrator と Legislature が goal を設計します。
その goal に対して、Plan / Do / Check / Act を1単位として回します。

## Role Split

- Orchestrator: 人間との窓口、task directory 作成、統合、最終報告
- Legislature: goal、contract、acceptance criteria を作る。実装しない
- Judiciary: check plan と verdict を作る。修正しない
- Executive: contract と check plan に従って実作業をする。自己採点しない

## Contract Metadata

`CONTRACT.md` には必ず次を記録します。

- `contract status`
- `accepted by`
- `goal derivation from user request`
- `independence mode`

実 subagent が使えない場合は `file-only` または `separate-prompt` と記録し、独立レビューを実施したとは書きません。

## Verification

作業中:

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
```

最終報告前:

```powershell
python scripts/check_task_structure.py --completion tasks/<task-dir>
```

テンプレート確認:

```powershell
python scripts/check_task_structure.py --structure --allow-template tasks/_template
```

検証していないことを「検証済み」と書いてはいけません。

## Human Authority

人間ユーザーが最終権限者です。
以下は人間承認なしに実行してはいけません。

- `governance/constitution.md` の変更
- `governance/rules/active.md` の変更
- contract 確定後の scope 変更
- 破壊的操作
- 外部公開、提出、release、deployment

## Source Discipline

SSOT は `governance/`、user-provided source、accepted contract、manually approved specification です。
`generated/` 配下の要約・候補・分析は参考情報であり、承認されるまで判断根拠にしてはいけません。
