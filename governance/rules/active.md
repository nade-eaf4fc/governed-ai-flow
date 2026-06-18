# Active Rules

この文書は現在有効な作業ルールです。
AI はこの文書を人間承認なしに変更してはいけません。

## Task Evidence

- 実作業タスクは `tasks/YYYY-MM-DD-HHMM-slug/` に証跡を残す。
- full task directory には `TASK.md`, `CONTRACT.md`, `PLAN.md`, `CHECKPLAN.md`, `EXECUTION_LOG.md`, `VERDICT.md`, `FINAL_REPORT.md`, `artifacts/`, `generated/` を含める。
- unrelated tasks を同じ task directory に混ぜない。
- governed task の粒度は PDCA サイクル単位にする。
- task がユーザーから与えられたら、まず goal を設計し、その goal に対して PDCA を回す。
- goal は `CONTRACT.md` の scope と acceptance criteria に反映する。

## Validation Modes

- `--structure` は既定の検証で、task の形を確認する。
- `--completion` は最終報告前に必須で、task の完了状態を確認する。
- `tasks/_template` は `--structure --allow-template` の時だけ PASS できる。
- `--completion` が fail する task を完了扱いしてはいけない。

## Contract Acceptance

- `CONTRACT.md` は `contract status`, `accepted by`, `goal derivation from user request` を記録する。
- 明確で低リスクな task は `accepted by: ai-assumed` を使える。
- goal が非自明、高リスク、破壊的、外部提出、または contract 後の scope 変更を含む場合は `accepted by: human-confirmed` を要求する。

## Independence Mode

- `CONTRACT.md` は `independence mode` を記録する。
- 許可される mode は `file-only`, `separate-prompt`, `real-subagent`, `human-review`。
- `file-only` は通常 task で許可されるが、独立レビューとは呼ばない。
- strict または高リスク task では `real-subagent` または `human-review` を使う。

## Task Mode Taxonomy

- `lite`: 小作業向けの将来モード。未実装。
- `full`: 現在の既定。7ファイル構成。
- `strict`: 高リスク用。強い独立性を要求する。

## Role Boundaries

- Legislature は実装しない。
- Judiciary は成果物を修正しない。
- Executive は acceptance criteria を変更しない。
- Executive は自分の成果を PASS 判定しない。
- Orchestrator は未解決判断を人間に戻す。

## Verification Integrity

- 実行していない検証を「実行済み」と書かない。
- 検証不能な項目は `skipped` とし、理由を書く。
- `VERDICT.md` の verdict は `PASS`, `FAIL`, `BLOCKED` のいずれかにする。
- FAIL 後の repair loop は最大2回。同じ失敗が2回続いたら人間に戻す。

## SSOT Discipline

- `generated/` 配下の情報を承認済みSSOTとして扱わない。
- AI が生成した要約・候補・分類・推測は、根拠ではなく参考情報として扱う。
- `VERDICT.md` と `FINAL_REPORT.md` は task evidence / decision record であり、単独では規範SSOTではない。
- 判断根拠が必要な場合は、SSOT または user-provided source を参照する。

## Safety

- 破壊的操作は人間承認なしに実行しない。
- 外部公開、提出、release、deployment は人間承認なしに実行しない。
- credential、secret、private token を成果物に書かない。
- active rules と constitution を command permission rules と混同しない。
