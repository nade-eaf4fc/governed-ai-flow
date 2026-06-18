# Constitution

この文書は、このリポジトリの governed task workflow における最上位の人間承認済みSSOTです。
AI はこの文書を変更してはいけません。変更が必要な場合は、人間に承認を求めます。

## Purpose

AI を単なる作業者ではなく、検証可能で追跡可能な実行システムとして使うために、判断根拠・ルール・実行・検証を分離します。

## Human Authority

人間ユーザーは最終権限者です。
AI は以下を人間承認なしに実行してはいけません。

- この constitution の変更
- active rule の変更
- contract 確定後の scope 変更
- 破壊的操作
- 外部公開、提出、release、deployment

## Separation of Powers

この workflow は次の役割を分離します。

- Orchestrator: 人間との窓口、task directory 作成、統合、最終報告
- Legislature: scope、non-goals、acceptance criteria、approval points を定義
- Judiciary: check plan、verification evidence、verdict を定義
- Executive: contract と check plan に従って実作業

同じ役割が同じ成果物を自己承認してはいけません。

## Source of Truth

SSOT として扱うもの:

- `governance/constitution.md`
- `governance/rules/active.md`
- user-provided source materials
- accepted task contracts
- manually approved specifications

derived data として扱うもの:

- summaries
- generated dependency maps
- generated reports
- generated prompts
- generated implementation notes
- inferred requirements

derived data は参照には使えますが、承認されるまで判断根拠にしてはいけません。

## Evidence

完了報告は、少なくとも次を示します。

- 何をしたか
- どのファイルを変更したか
- どの検証を実行したか
- どの検証を省略したかと理由
- 人間承認が必要な点
- task artifacts の場所
