# AI-Personalized Ransom Note Research
# Safe educational message-awareness demonstration

messages = [
    {
        "message": "Your company account needs a routine password update.",
        "sender": "IT Support"
    },
    {
        "message": "Urgent! Your company data is at risk. Contact an unknown sender.",
        "sender": "Unknown Sender"
    },
    {
        "message": "Please review the attached security awareness guidelines.",
        "sender": "Security Team"
    }
]

def classify_message(message):
    suspicious_words = [
        "urgent",
        "at risk",
        "unknown sender",
        "immediate action"
    ]

    message_lower = message.lower()

    for word in suspicious_words:
        if word in message_lower:
            return "Suspicious Message"

    return "Normal Awareness Message"


print("MESSAGE AWARENESS DEMONSTRATION")
print("-" * 40)

for item in messages:
    result = classify_message(item["message"])

    print("\nSender:", item["sender"])
    print("Message:", item["message"])
    print("Classification:", result)

print("\nDemonstration completed.")