# Incident Response Report

Client: MetroCare Finance Pvt. Ltd.  
Consultant: Ahammed Zidan M  
Incident Type: Phishing-led endpoint compromise simulation  
Severity: High

## Executive Summary

This simulated incident involved a user opening a phishing attachment that spawned PowerShell, contacted a suspicious remote endpoint, created persistence, staged finance documents, and attempted outbound data transfer. The SOC contained the endpoint, removed persistence, reset credentials, blocked suspicious domains, and added detection logic for similar behavior.

No real systems, malware, credentials, or third-party targets were used. The project is a safe local incident response lab.

## Methodology

1. Reviewed simulated incident events.
2. Reconstructed the timeline from first user action to closure.
3. Identified high severity phases and affected host.
4. Mapped attacker behavior to MITRE ATT&CK.
5. Documented containment, eradication, recovery, and lessons learned.
6. Produced recruiter-ready reporting and portfolio material.

## Incident Timeline

| Time | Phase | Event | Severity | MITRE |
| --- | --- | --- | --- | --- |
| 09:02 | Initial Access | Phishing email opened | Medium | T1566.001 |
| 09:05 | Execution | Office macro spawned PowerShell | High | T1059.001 |
| 09:07 | Command and Control | Suspicious outbound connection | High | T1071.001 |
| 09:11 | Persistence | Registry Run key created | High | T1547.001 |
| 09:16 | Credential Access | Credential discovery command | Medium | T1552 |
| 09:24 | Discovery | Local admin group queried | Medium | T1069.001 |
| 09:31 | Collection | Archive created in temp directory | High | T1560.001 |
| 09:36 | Exfiltration | Large outbound transfer attempt | High | T1041 |
| 09:40 | Containment | Endpoint isolated | Info | IR-CONTAIN |
| 09:49 | Eradication | Persistence removed | Info | IR-ERADICATE |
| 10:12 | Recovery | Password reset completed | Info | IR-RECOVER |
| 11:22 | Closure | Incident closed | Info | IR-CLOSE |

## Impact Assessment

- Affected asset: MCF-WIN-044.
- Affected user: finance.user.
- Confirmed exfiltration: not confirmed.
- Attempted exfiltration: blocked by proxy.
- Business impact: high due to staged finance documents and attempted outbound transfer.

## MITRE ATT&CK Mapping

- T1566.001 - Spearphishing Attachment
- T1059.001 - PowerShell
- T1071.001 - Web Protocols
- T1547.001 - Registry Run Keys / Startup Folder
- T1552 - Unsecured Credentials
- T1069.001 - Local Groups
- T1560.001 - Archive via Utility
- T1041 - Exfiltration Over C2 Channel

## Containment Actions

- Isolated endpoint from the network.
- Blocked suspicious domains at proxy.
- Revoked user sessions.
- Reset impacted user password.

## Eradication Actions

- Removed persistence registry key.
- Quarantined suspicious script path.
- Reviewed command history and staged archive location.

## Recovery Actions

- Re-enabled endpoint monitoring.
- Confirmed no additional high-severity alerts after cleanup.
- Closed incident after containment and lessons learned.

## Recommendations

- Block Office child processes where business allows.
- Alert on encoded PowerShell commands.
- Enforce phishing-resistant MFA.
- Improve proxy alerting for rare domain uploads.
- Add endpoint detection rule for registry Run key creation.
- Conduct phishing awareness training for finance users.

## Conclusion

This project demonstrates the complete incident response cycle: detection, triage, containment, eradication, recovery, reporting, and lessons learned.
