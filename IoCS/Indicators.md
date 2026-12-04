Indicators of Compromise (IoCs)

Topic 1: AI Data-Leak Prioritization Ransomware

Research Scope

This project studies a hypothetical AI-assisted ransomware variant that prioritizes sensitive enterprise data. This is a defensive research concept, not a confirmed real-world malware sample.

Observed Demonstration Indicators

Indicator| Value| Classification
Synthetic text marker| YOUR_FILES_ARE_LOCKED| Test indicator
Synthetic text marker| PAYMENT_REQUIRED| Test indicator
Synthetic text marker| RECOVERY_INSTRUCTIONS| Test indicator
YARA rule| Research_Demo_Ransomware_Indicators| Detection rule
Test file| text sample.txt| Harmless test artifact

Potential Defensive Indicators

- Unusual access to sensitive data repositories.
- Unexpected bulk file-read activity.
- Unusual data transfer volumes.
- Abnormal access by privileged accounts.
- Unexpected changes in file access patterns.

Detection Recommendations

1. Monitor unusual file-access activity.
2. Enable data loss prevention (DLP).
3. Review privileged account activity.
4. Monitor abnormal outbound network traffic.
5. Maintain secure offline backups.
6. Investigate alerts using endpoint detection tools.

Important Note

The indicators listed above are research and demonstration indicators. They are not verified IoCs from a real ransomware campaign.