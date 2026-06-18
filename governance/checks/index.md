# Check Index

この文書は、governed task で利用できる検証方法の入口です。

## Structure Check

作業中の task では structure check を使います。

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
```

既定でも structure check です。

```powershell
python scripts/check_task_structure.py tasks/<task-dir>
```

確認内容:

- required files
- required directories
- required headings
- duplicate required headings
- task directory name
- `VERDICT.md` verdict format

## Completion Check

最終報告前には completion check を使います。

```powershell
python scripts/check_task_structure.py --completion tasks/<task-dir>
```

確認内容:

- structure check の全項目
- required task files の TODO 残存
- 空の必須セクション
- `verdict: BLOCKED`
- 未記入の `FINAL_REPORT.md`

## Template Check

`tasks/_template` は完成タスクではありません。
構造だけを確認する場合は明示的に許可します。

```powershell
python scripts/check_task_structure.py --structure --allow-template tasks/_template
```

## Task-Specific Checks

Judiciary は `CHECKPLAN.md` に、そのタスク固有の検証を列挙します。

例:

- tests
- lint
- typecheck
- rendered artifact inspection
- citation/source check
- prompt/spec consistency check
- file naming check

## Evidence Rule

検証は、実行コマンド・結果・確認したファイル・省略理由を記録します。
実行していない検証を合格扱いしてはいけません。
