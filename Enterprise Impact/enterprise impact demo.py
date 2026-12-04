# Enterprise Impact Assessment
# Safe defensive cybersecurity research simulation

assets = [
    {
        "name": "Customer Database",
        "criticality": 10,
        "data_sensitivity": 9,
        "business_dependency": 10
    },
    {
        "name": "Financial Application",
        "criticality": 9,
        "data_sensitivity": 8,
        "business_dependency": 9
    },
    {
        "name": "Employee Portal",
        "criticality": 5,
        "data_sensitivity": 4,
        "business_dependency": 5
    },
    {
        "name": "Email Server",
        "criticality": 8,
        "data_sensitivity": 7,
        "business_dependency": 8
    },
    {
        "name": "Backup Server",
        "criticality": 10,
        "data_sensitivity": 10,
        "business_dependency": 10
    }
]


def calculate_impact(asset):
    score = (
        asset["criticality"] * 0.4
        + asset["data_sensitivity"] * 0.3
        + asset["business_dependency"] * 0.3
    )

    return round(score, 2)


def get_priority(score):
    if score >= 8:
        return "Critical"