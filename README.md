# Lead Routing Workflow - Task 4

A local-only test and documentation project for a simulated lead-routing workflow.

## Deliverables
- `workflow.py` - reproducible local workflow processor.
- `practice-data.csv` - original supplied practice input.
- `workflow-output.csv` - processed output with owner and workflow status.
- `validation-results.csv` - expected vs observed validation results.
- `validation-evidence.txt` - readable test evidence for five cases.
- `runbook.md` - setup, workflow, assumptions, recovery and limitations.
- `data-dictionary.csv`, `mock-input.json`, `validation-template-original.csv` - supplied reference files.

## Run
Requires Python 3. From this folder:

```bash
python workflow.py practice-data.csv
```

## Safety
Synthetic practice data only. No credentials, real personal data, real outreach, production accounts, or external API calls are used.
