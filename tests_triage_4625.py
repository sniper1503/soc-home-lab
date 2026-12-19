import csv
from pathlib import Path

from triage_4625 import load_failed_logons


def test_load_failed_logons_counts_only_event_4625(tmp_path: Path) -> None:
    csv_path = tmp_path / "events.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["timestamp", "event_id", "source", "user", "host"],
        )
        writer.writeheader()
        writer.writerow({"timestamp": "2025-01-01T10:00:00Z", "event_id": "4625", "source": "192.0.2.15", "user": "lab-user", "host": "WIN-LAB-01"})
        writer.writerow({"timestamp": "2025-01-01T10:01:00Z", "event_id": "4625", "source": "192.0.2.15", "user": "lab-user", "host": "WIN-LAB-01"})
        writer.writerow({"timestamp": "2025-01-01T10:02:00Z", "event_id": "4624", "source": "192.0.2.15", "user": "lab-user", "host": "WIN-LAB-01"})

    assert load_failed_logons(csv_path)[("192.0.2.15", "lab-user")] == 2
