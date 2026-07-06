def analyze_message(message):
    message = message.lower()

    suspicious_keywords = [
        "urgent",
        "verify your account",
        "click here",
        "login",
        "password",
        "bank",
        "limited time",
        "winner",
        "congratulations",
        "claim your prize",
        "free",
        "update your account",
        "verify your identity"
    ]

    suspicious_links = [
        "http://",
        "https://bit.ly",
        "tinyurl",
        ".ru",
        ".tk"
    ]

    red_flags = []

    #suspicious keyword detection
    for keyword in suspicious_keywords:
        if keyword in message:
            red_flags.append(f"Suspicious keyword detected: '{keyword}'")

    #suspicious link detection
    for link in suspicious_links:
        if link in message:
            red_flags.append(f"Suspicious link detected: '{link}'")
    
    #asking for password
    if "password" in message:
        red_flags.append("Requests sensitive information.")

    #results
    print("\n-----Phishing Analysis Report-----")

    if red_flags:
        print("\nPotential phishing attempt detected!\n")
        print("Red Flags Found:")
        for flag in red_flags:
            print("-", flag)

        print("\nWhy is this message unsafe?")
        print("- It may try to stael personal information.")
        print("- It may redirect you to a fake website.")
        print("- It creates urgency to pressure you into acting quickly.")
        print("- It could install malware or steal your credentials.")
    else:
        print("No obvious phishing indicators detected.")
        print("However, always verify unknown messages before clicking links.")

while True:
    print("\n=====Phishing Awareness Analyzer=====")

    message = input("\nPaste the email or message to analyze:\n")

    analyze_message(message)

    again = input("\nWould you like to analyze another message? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using the Phishing Awareness Analyzer.")
        break
    