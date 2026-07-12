# Incident Response Timeline Summary

Total events: 15
High severity events: 5
MITRE techniques mapped: 8
Final incident severity: High

## Severity Counts

- Medium: 3
- High: 5
- Info: 7

## Incident Phases

- Initial Access: 1
- Execution: 1
- Command and Control: 1
- Persistence: 1
- Credential Access: 1
- Discovery: 1
- Collection: 1
- Exfiltration: 1
- Containment: 2
- Eradication: 1
- Recovery: 2
- Lessons Learned: 1
- Closure: 1

## High Severity Timeline

- 2026-07-12T09:05:42+05:30 | Execution | Office macro spawned PowerShell | T1059.001
- 2026-07-12T09:07:10+05:30 | Command and Control | Suspicious outbound connection | T1071.001
- 2026-07-12T09:11:25+05:30 | Persistence | Persistence registry key created | T1547.001
- 2026-07-12T09:31:55+05:30 | Collection | Archive created in temp directory | T1560.001
- 2026-07-12T09:36:18+05:30 | Exfiltration | Large outbound transfer attempt | T1041

## MITRE Techniques

- T1041
- T1059.001
- T1069.001
- T1071.001
- T1547.001
- T1552
- T1560.001
- T1566.001
