AI-Assisted Recovery Disruption Research – Architecture

1. Overview

This architecture describes a defensive research model for identifying risks that could delay or disrupt an organization's ransomware recovery process.

The design uses synthetic backup and recovery data. It does not modify, delete, encrypt, or access real backups.

2. Architecture Components

A. Synthetic Data Input

The system receives sample records describing:

- Backup status
- Last successful backup time
- Backup availability
- Recovery test status
- Recovery priority

B. Data Processing

The system checks the sample records for missing backups, outdated backup dates, and failed recovery tests.

C. Risk Assessment

A rule-based