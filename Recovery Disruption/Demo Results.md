Recovery Disruption – Demo Results

1. Objective

The objective of this demonstration is to assess synthetic backup records and identify possible recovery weaknesses using simple rule-based checks.

2. Sample Input

The demonstration uses three fictional systems:

System| Backup Status| Days Since Backup| Recovery Test
Finance Server| Successful| 1| Passed
HR Server| Failed| 5| Not Tested
Database Server| Successful| 10| Failed

3. Expected Results

System| Expected Risk Level| Reason
Finance Server| Low Risk| Recent successful backup and passed recovery test
HR Server| High Risk| Failed backup and recovery test not completed
Database Server| High Risk| Old backup and failed recovery test

4. Observations

- Finance Server has a low recovery risk in this sample.
- HR Server requires investigation because its backup failed.
- Database Server requires attention because its backup is outdated and its recovery test failed.
- Recovery testing helps identify weaknesses before an actual incident.

5. Conclusion

The demonstration shows how simple rule-based checks can help prioritize backup and recovery issues.

This is a safe educational simulation using synthetic records. It is not a trained AI model and does not interact with real backup systems.