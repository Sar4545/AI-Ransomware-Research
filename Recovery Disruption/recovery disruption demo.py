# Safe Recovery Disruption Research Demo
# Uses synthetic data only. Does not access or modify real backups.

backup_records = [
    {
        "system": "Finance Server",
        "backup_status": "Successful",
        "days_since_backup": 1,
        "recovery_test": "Passed"
    },
    {
        "system": "HR Server",
        "backup_status": "Failed",
        "days_since_backup": 5,
        "recovery_test": "Not Tested"
    },
    {
        "system": "Database Server",
        "backup_status": "Successful",
        "days_since_backup": 10,
        "recovery_test": "Failed"
    }
]


def assess_recovery_risk(record):
    score = 0

    if record["backup_status"] == "Failed":
        score += 3

    if record["days_since_backup"] > 7:
        score += 2

    if record["recovery_test"] == "Failed":
        score += 3
    elif record["recovery_test"] == "Not Tested":
        score += 1

    if score >= 5:
        return "High Risk"
    elif score >= 2:
        return "Medium Risk"
    else:
        return "Low"