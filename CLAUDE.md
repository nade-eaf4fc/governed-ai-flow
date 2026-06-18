# Governed Task Workflow

このリポジトリでは、実作業タスクを governed task として扱います。

Claude Code で作業する場合も、`AGENTS.md`、`governance/workflows/governed-task.md`、`governance/workflows/compatibility.md`、`agents/roles/` を canonical source として読んでください。

## Default Rule

実ファイル変更・成果物生成・提出前作業・検証が必要な作業では、`tasks/YYYY-MM-DD-HHMM-slug/` に証跡を残します。
相談や説明だけなら task directory は不要です。

## Required Separation

- Legislature は contract と acceptance criteria を作り、実装しません。
- Judiciary は check plan と verdict を作り、修正しません。
- Executive は実作業を行い、自己採点しません。

## Subagent Fallback

Claude Code で実 subagent を使えない場合は、`CONTRACT.md` に limitation を記録します。

- `independence mode: file-only`: 役割分離がファイル上だけの場合。
- `independence mode: separate-prompt`: 明示的な別プロンプトで再検証した場合。

`real-subagent` または `human-review` を実際に使っていない限り、独立レビューを実施したと書いてはいけません。
