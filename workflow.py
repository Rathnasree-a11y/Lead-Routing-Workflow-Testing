#!/usr/bin/env python3
"""Local-only simulated lead routing workflow. No network calls or real outreach."""
import csv, json, sys
from pathlib import Path

REQUIRED = ["event_id", "lead_id", "segment", "status", "attempt"]
OWNER = {"Small business": "Small Business Team", "Mid-market": "Mid-Market Team", "Enterprise": "Enterprise Team"}
STATUS = {"open": "Active Lead", "pending": "Follow-up Required", "closed": "Stop Routing"}

def route_records(records):
    output, rejected, seen = [], [], set()
    for row_num, row in enumerate(records, start=1):
        missing = [f for f in REQUIRED if f not in row or row[f] is None or str(row[f]).strip() == ""]
        if missing:
            rejected.append({"row": row_num, "reason": "missing required field(s): " + ", ".join(missing)})
            continue
        event_id = str(row["event_id"]).strip()
        if event_id in seen:
            rejected.append({"row": row_num, "reason": "duplicate event_id ignored: " + event_id})
            continue
        seen.add(event_id)
        segment = str(row["segment"]).strip()
        status = str(row["status"]).strip().lower()
        if segment not in OWNER:
            rejected.append({"row": row_num, "reason": "invalid segment: " + segment})
            continue
        if status not in STATUS:
            rejected.append({"row": row_num, "reason": "invalid status: " + status})
            continue
        try:
            attempt = int(row["attempt"])
            if attempt < 1:
                raise ValueError
        except (TypeError, ValueError):
            rejected.append({"row": row_num, "reason": "attempt must be a positive integer"})
            continue
        output.append({**{f: row[f] for f in REQUIRED},
                       "assigned_owner": OWNER[segment],
                       "workflow_status": STATUS[status],
                       "event_result": "Processed"})
    return output, rejected

def simulate_retry():
    """Deterministic local simulation: first delivery fails, second succeeds."""
    attempts = ["Simulated transient failure", "Recovered: processed successfully"]
    return {"event_id": "SYNTH-RETRY-001", "attempt_log": attempts,
            "final_result": "Recovered successfully", "real_outreach": False}

def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("practice-data.csv")
    with src.open(newline="", encoding="utf-8-sig") as f:
        records = list(csv.DictReader(f))
    output, rejected = route_records(records)
    with open("workflow-output.csv", "w", newline="", encoding="utf-8") as f:
        fields = REQUIRED + ["assigned_owner", "workflow_status", "event_result"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(output)
    with open("rejected-events.json", "w", encoding="utf-8") as f:
        json.dump(rejected, f, indent=2)
    with open("retry-simulation.json", "w", encoding="utf-8") as f:
        json.dump(simulate_retry(), f, indent=2)
    print(f"Input records: {len(records)}")
    print(f"Processed records: {len(output)}")
    print(f"Rejected/ignored records: {len(rejected)}")
    print("Retry simulation: " + simulate_retry()["final_result"])

if __name__ == "__main__": main()
