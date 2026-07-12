# Interview Preparation

## 1. What was the incident scenario?

Answer: A phishing attachment triggered PowerShell execution, persistence, data staging, and attempted exfiltration in a fictional finance environment.

## 2. Why was it High severity?

Answer: The endpoint showed execution, persistence, collection, and attempted exfiltration involving finance documents.

## 3. What MITRE techniques were mapped?

Answer: T1566.001, T1059.001, T1071.001, T1547.001, T1552, T1069.001, T1560.001, and T1041.

## 4. What containment actions were taken?

Answer: Endpoint isolation, suspicious domain blocking, session revocation, and password reset.

## 5. What detection would you add?

Answer: Alert on Office processes spawning encoded PowerShell and registry Run key creation.

## 6. How do you know this is safe?

Answer: All evidence is simulated JSON data and no real malware, systems, or users were involved.

## 7. What would you tell management?

Answer: The incident was contained, exfiltration was attempted but blocked, and detection improvements were added to reduce recurrence.

## 8. What would you improve next?

Answer: Add sample SIEM queries, endpoint telemetry screenshots, and a formal incident ticket template.
