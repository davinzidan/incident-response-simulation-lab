# Incident Response Simulation Lab

![Project](https://img.shields.io/badge/Project-Incident%20Response-blue)
![MITRE](https://img.shields.io/badge/MITRE-ATT%26CK-red)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Safety](https://img.shields.io/badge/Safety-Authorized%20Lab-success)

![Incident Response Simulation Lab](assets/incident-response-linkedin-cover.svg)

Client: MetroCare Finance Pvt. Ltd.  
Consultant: Ahammed Zidan M  
Role Simulation: SOC Analyst / Incident Response Analyst  
Project Type: Enterprise incident response simulation

## Executive Summary

This project simulates a phishing-led endpoint compromise in a fictional finance environment. It demonstrates how a junior SOC or incident response analyst can triage alerts, build an incident timeline, map activity to MITRE ATT&CK, classify severity, and produce a professional incident report.

## Business Problem

MetroCare Finance needs a repeatable incident response workflow for suspicious login, malware execution, persistence, privilege escalation, and data staging events. The security team wants a safe training project that proves evidence handling, timeline analysis, containment planning, and executive reporting.

## Scope

In scope:

- Local simulated incident evidence.
- Timeline reconstruction.
- MITRE ATT&CK mapping.
- Incident severity classification.
- Containment, eradication, and recovery plan.
- GitHub, portfolio, and LinkedIn-ready deliverables.

Out of scope:

- Real malware.
- Real third-party systems.
- Credential attacks.
- Unauthorized scanning or exploitation.
- Production data.

## Quick Start

```bash
python3 scripts/analyze_incident_timeline.py
cat evidence/incident-summary.md
```

## Results

| Metric | Value |
| --- | --- |
| Simulated events | 15 |
| Incident phases | 6 |
| High severity events | 5 |
| MITRE techniques mapped | 8 |
| Final incident severity | High |

## Repository Structure

```text
.
├── assets/
├── docs/
├── evidence/
├── linkedin/
├── portfolio/
├── reports/
├── screenshots/
└── scripts/
```

## Key Deliverables

- `reports/incident-response-report.md`
- `reports/executive-summary.md`
- `reports/recommendations.md`
- `docs/step-by-step-guide.md`
- `docs/interview-prep.md`
- `docs/resume-bullets.md`
- `linkedin/linkedin-post.md`
- `portfolio/project-card.md`
- `evidence/incident-events.json`
- `evidence/incident-summary.md`

## Disclaimer

This is a safe local lab using fictional client context and simulated evidence. No real systems were attacked.
