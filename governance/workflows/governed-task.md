# Governed Task Workflow

この文書は、このリポジトリの canonical workflow です。

## When To Use

実ファイル変更、成果物生成、提出前作業、検証が必要な作業では使います。
相談、説明、設計ブレインストーミング、単純な質問回答では task directory を作らなくてかまいません。

## Directory Protocol

新規タスクは次の形式で作ります。

```text
tasks/YYYY-MM-DD-HHMM-short-slug/
```

必須要素:

- `TASK.md`
- `CONTRACT.md`
- `PLAN.md`
- `CHECKPLAN.md`
- `EXECUTION_LOG.md`
- `VERDICT.md`
- `FINAL_REPORT.md`
- `artifacts/`
- `generated/`

作成:

```powershell
python scripts/new_task.py --title "<title>" --slug "<slug>"
```

## Task Granularity

三権分立は PDCA サイクル単位で行います。
ユーザーから task が与えられたとき、AI は依頼文をそのまま実行対象にしてはいけません。
まず Orchestrator と Legislature が依頼から goal を設計し、その goal に対して PDCA を回します。

PDCA の定義:

- Plan: user request から goal、scope、non-goals、acceptance criteria、check plan を設計する
- Do: contract と check plan に従って実行する
- Check: 成果物が goal と acceptance criteria を満たすか evidence に基づいて判定する
- Act: 完了、repair、分割、次タスク化、人間承認待ちのいずれかを判断する

goal が大きすぎて1回のPDCAで検証できない場合は task を分割します。
goal が小さすぎて検証や改善判断が成立しない場合は、相談扱いにするか近い作業とまとめます。

## Cycle

1. Orchestrator が user request を `TASK.md` に記録する。
2. Legislature が `CONTRACT.md` に goal、scope、non-goals、acceptance criteria、approval points を定義する。
3. Orchestrator が `PLAN.md` に実行計画を書く。
4. Judiciary が `CHECKPLAN.md` に検証手順を書く。
5. Executive が contract と check plan に従って作業し、`EXECUTION_LOG.md` を更新する。
6. Judiciary が成果物を検証し、`VERDICT.md` に `PASS`, `FAIL`, `BLOCKED` のいずれかを書く。
7. FAIL の場合、Orchestrator は最大2回まで Executive に repair を依頼できる。
8. Orchestrator が `FINAL_REPORT.md` を作成し、人間向けに要点を返す。

## Validation Modes

作業中は structure validation を使います。
最終報告前には completion validation を使います。

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
python scripts/check_task_structure.py --completion tasks/<task-dir>
python scripts/check_task_structure.py --structure --allow-template tasks/_template
```

- `--structure`: required files、required directories、required headings、duplicate required headings、task directory naming、verdict format を検査する。
- `--completion`: structure に加えて、TODO、空の必須セクション、`verdict: BLOCKED`、未記入の `FINAL_REPORT.md` を fail にする。
- `tasks/_template` は completed task ではないため、`--structure --allow-template` の時だけ PASS できる。

## Task Modes

- `lite`: 小作業向けの将来モード。1ファイル evidence 生成はまだ未実装。
- `full`: 現在の既定。7ファイル構成の task directory。
- `strict`: 高リスク用。`real-subagent` または `human-review` を要求する。

## Contract Acceptance

`CONTRACT.md` は次を記録します。

- `contract status`: `draft` または `accepted`
- `accepted by`: `ai-assumed`, `human-confirmed`, `not accepted`
- `goal derivation from user request`

scope が明確で低リスクな場合だけ `accepted by: ai-assumed` を使えます。
goal が非自明、高リスク、または contract 確定後の scope 変更を含む場合は `accepted by: human-confirmed` を要求します。

## Independence Mode

`CONTRACT.md` は次のいずれかの independence mode を記録します。

- `file-only`
- `separate-prompt`
- `real-subagent`
- `human-review`

`file-only` は通常の full task では許可されますが、独立レビューとは呼びません。
strict task では `real-subagent` または `human-review` を使います。
詳細は `governance/workflows/compatibility.md` を参照します。

## Role Files

- `agents/roles/orchestrator.md`
- `agents/roles/legislature.md`
- `agents/roles/judiciary.md`
- `agents/roles/executive.md`

## Stop Conditions

次の場合は作業を止め、人間に戻します。

- output を変える ambiguity がある
- active rule または constitution の変更が必要
- destructive action が必要
- external publication, submission, release, deployment が必要
- Judiciary が `BLOCKED` を返した
- 同じ失敗が2回続いた
- 必要な source、credential、dataset、tool がない

## Verification

Judiciary が指定した task-specific checks を実行し、結果を `VERDICT.md` と `FINAL_REPORT.md` に反映します。
最終報告前には必ず completion validation を通します。
