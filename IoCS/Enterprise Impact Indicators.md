Enterprise Impact Indicators

1. Purpose

This document records synthetic indicators that can help security teams investigate potential ransomware-related incidents affecting enterprise operations.

These are educational indicators, not verified IoCs from a real ransomware campaign.

2. Synthetic Enterprise Indicators

Indicator| Example| Potential Concern
Critical application unavailable| Financial application offline| Business disruption
Unexpected file changes| Unusual modifications to business files| Data integrity concern
Backup failure| Scheduled backup unsuccessful| Recovery risk
Unusual account activity| Unexpected privileged login| Possible account compromise
Network anomaly| Unexpected communication between systems| Requires investigation
Multiple security alerts| Several critical assets report alerts| Potential widespread incident

3. Fictional Enterprise Assets

The research demonstration uses these fictional assets:

- Customer Database
- Financial Application
- Employee Portal
- Email Server
- Backup Server

4. Investigation Recommendations

- Identify potentially affected enterprise assets.
- Review endpoint and SIEM alerts.
- Examine authentication logs.
- Check file integrity