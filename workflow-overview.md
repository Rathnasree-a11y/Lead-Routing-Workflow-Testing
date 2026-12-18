# Original-to-output workflow

`practice-data.csv` (24 records; event_id, lead_id, segment, status, attempt)
        -> required-field and allowed-value checks
        -> duplicate event_id check
        -> segment owner assignment + status mapping
        -> `workflow-output.csv`

Invalid or duplicate rows are logged separately in `rejected-events.json`. A separate synthetic retry case is documented in `retry-simulation.json`.
