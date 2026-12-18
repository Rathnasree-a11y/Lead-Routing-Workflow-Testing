# Runbook - Test and Document Lead Routing Workflow

## Purpose
Test a fictional lead-routing workflow, including duplicate event handling and simulated failure recovery. This is a local practice exercise only; it performs no real outreach.

## Inputs
- `practice-data.csv`: supplied practice input (24 records, 5 fields).
- `data-dictionary.csv`: supplied field definitions.
- Fields are preserved as supplied: `event_id`, `lead_id`, `segment`, `status`, `attempt`.
- `event_id` and `lead_id` are identifiers and must remain text. `attempt` is a positive integer.

## Setup
Use Python 3. Run from the project folder:

```bash
python workflow.py practice-data.csv
```

The script writes `workflow-output.csv`, `rejected-events.json`, and `retry-simulation.json` in the current folder.

## Workflow
1. Read the supplied CSV.
2. Check required fields are present and non-empty.
3. Ignore repeated `event_id` values after the first occurrence.
4. Validate segment against Small business, Mid-market, Enterprise.
5. Validate status against open, pending, closed; validate attempt as a positive integer.
6. Assign the segment owner and map status to a workflow label.
7. Write processed rows to the output and rejected/ignored rows to a JSON log.
8. Run the synthetic retry scenario to demonstrate failure recovery.

## Routing assumptions
- Small business -> Small Business Team
- Mid-market -> Mid-Market Team
- Enterprise -> Enterprise Team
- open -> Active Lead
- pending -> Follow-up Required
- closed -> Stop Routing

These routing rules are carried forward from the preceding simulated lead-routing workflow. If the preceding task output is unavailable, they form the reconstructed baseline for this practice run.

## Validation
See `validation-results.csv` and `validation-evidence.txt` for expected results, observed results, and evidence for normal input, empty input, invalid status, duplicate event, and retry recovery.

## Recovery and duplicate policy
A duplicate `event_id` is ignored to prevent processing the same event twice. The retry example is a deterministic local simulation: one transient failure followed by a successful retry. It does not call an external API.

## Limitations
- All records are fictional practice data.
- Failure recovery is simulated, not tested against a live service.
- No real outreach, account access, webhook, or production integration is performed.
- The workflow is a simple reproducible baseline, not a production-grade queue or database-backed idempotency system.
