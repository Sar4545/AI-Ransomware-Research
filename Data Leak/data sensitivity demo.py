# AI Data-Leak Prioritization
# Safe Data Sensitivity Classification Demo

# Sample dataset (synthetic data only)

records = [
    {"name": "Customer Records", "type": "personal"},
    {"name": "Company Budget", "type": "financial"},
    {"name": "Public Notice", "type": "public"},
    {"name": "Employee Records", "type": "personal"},
    {"name": "Product Information", "type": "public"}
]

# Classification function

def classify_data(data_type):

    if data_type == "personal":
        return "High", 90

    elif data_type == "financial":
        return "High", 85

    elif data_type == "public":
        return "Low", 20

    else:
        return "Medium", 50


# Display results

print("AI DATA SENSITIVITY CLASSIFIER")
print("--------------------------------")

for record in records:

    category, score = classify_data(record["type"])

    print("Data:", record["name"])
    print("Sensitivity:", category)
    print("Risk Score:", score)
    print("--------------------------------")