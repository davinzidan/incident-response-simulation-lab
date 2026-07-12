import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
events = json.loads((ROOT / "evidence" / "incident-events.json").read_text(encoding="utf-8"))

severity_counts = Counter(event["severity"] for event in events)
phase_counts = Counter(event["phase"] for event in events)
mitre = sorted({event["mitre"] for event in events if event["mitre"].startswith("T")})
high_events = [event for event in events if event["severity"] == "High"]

summary = [
    "# Incident Response Timeline Summary",
    "",
    f"Total events: {len(events)}",
    f"High severity events: {len(high_events)}",
    f"MITRE techniques mapped: {len(mitre)}",
    "Final incident severity: High",
    "",
    "## Severity Counts",
    "",
]

for severity, count in severity_counts.items():
    summary.append(f"- {severity}: {count}")

summary.extend(["", "## Incident Phases", ""])
for phase, count in phase_counts.items():
    summary.append(f"- {phase}: {count}")

summary.extend(["", "## High Severity Timeline", ""])
for event in high_events:
    summary.append(f"- {event['timestamp']} | {event['phase']} | {event['event']} | {event['mitre']}")

summary.extend(["", "## MITRE Techniques", ""])
for technique in mitre:
    summary.append(f"- {technique}")

(ROOT / "evidence" / "incident-summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

print("Completed Incident Response Simulation Lab")
print(f"Events analyzed: {len(events)}")
print(f"High severity events: {len(high_events)}")
print("Summary: evidence/incident-summary.md")
