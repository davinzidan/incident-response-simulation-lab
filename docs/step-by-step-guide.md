# Step-by-Step Guide

## 1. Run The Timeline Analyzer

```bash
python3 scripts/analyze_incident_timeline.py
```

Why: this reads simulated incident events and generates a timeline summary.

Expected output:

```text
Completed Incident Response Simulation Lab
Events analyzed: 15
High severity events: 5
Summary: evidence/incident-summary.md
```

## 2. Review Evidence

```bash
cat evidence/incident-summary.md
```

Why: this confirms event counts, severity, phases, and MITRE mappings.

## 3. Review The Report

```bash
sed -n '1,220p' reports/incident-response-report.md
```

Why: this demonstrates professional incident response documentation.

## Screenshots To Take

- `01-project-folder-structure.png` - repository structure.
- `02-timeline-script-output.png` - terminal script output.
- `03-incident-summary.png` - generated evidence summary.
- `04-report-preview.png` - incident report.
- `05-linkedin-cover.png` - final cover image.

## Safety Boundary

Do not run malware, test real targets, or use real credentials. This lab uses only simulated evidence.
