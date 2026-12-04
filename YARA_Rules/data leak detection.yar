rule Research_Demo_Ransomware_Indicators
{
    meta:
        description = "Safe demonstration rule for identifying synthetic ransom-note markers"
        author = "Cybersecurity Research Project"
        purpose = "Defensive research and education"
        severity = "Informational"

    strings:
        $marker1 = "YOUR_FILES_ARE_LOCKED" ascii
        $marker2 = "PAYMENT_REQUIRED" ascii
        $marker3 = "RECOVERY_INSTRUCTIONS" ascii

    condition:
        any of them
}