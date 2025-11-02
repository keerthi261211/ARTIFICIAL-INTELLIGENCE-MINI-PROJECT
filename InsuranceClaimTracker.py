# -------------------------------------------
# Insurance Claim Tracker - Mini Project (Python)
# Author: Keerthana K
# Features:
#   - Login system
#   - View existing claims
#   - Add new claims
#   - Rule-based AI checks for suspicious claims
# -------------------------------------------

# --- Simple login credentials ---
USERS = {
    "admin": "1234",
    "user": "pass"
}

# --- Preloaded insurance claim data ---
claims = [
    {
        "Claim ID": 101,
        "Name": "Alice Kumar",
        "Policy No": "POL1001",
        "Claim Amount": 120000,
        "Policy Limit": 100000,
        "Type": "Hospitalization",
        "Days Since Policy Start": 10,
        "Claims Last Year": 0,
        "Flagged": "YES",
        "Reason": "Amount exceeds limit; Large claim soon after policy start"
    },
    {
        "Claim ID": 102,
        "Name": "Balan R",
        "Policy No": "POL1002",
        "Claim Amount": 40000,
        "Policy Limit": 50000,
        "Type": "Accident",
        "Days Since Policy Start": 300,
        "Claims Last Year": 1,
        "Flagged": "NO",
        "Reason": "-"
    },
    {
        "Claim ID": 103,
        "Name": "Cathy P",
        "Policy No": "POL1003",
        "Claim Amount": 2000,
        "Policy Limit": 300000,
        "Type": "Theft",
        "Days Since Policy Start": 200,
        "Claims Last Year": 3,
        "Flagged": "YES",
        "Reason": "Multiple claims in last year"
    }
]


# --- Function to check AI rules ---
def check_suspicious(amount, limit, last_year, days):
    reasons = []
    if amount > 1.05 * limit:
        reasons.append("Amount exceeds policy limit by >5%")
    if last_year >= 3:
        reasons.append("Multiple claims in last year")
    if days < 30 and amount > 0.5 * limit:
        reasons.append("Large claim soon after policy start")
    flagged = "YES" if reasons else "NO"
    reason_text = "; ".join(reasons) if reasons else "-"
    return flagged, reason_text


# --- Login system (password visible for VS Code) ---
def login():
    print("=== Insurance Claim Tracker ===")
    username = input("Enter username: ")
    password = input("Enter password: ")  # visible input for VS Code

    if username in USERS and USERS[username] == password:
        print(f"\nWelcome, {username}! Login successful.\n")
        return True
    else:
        print("\nInvalid credentials. Try again.\n")
        return False


# --- View all claims ---
def show_claims():
    print("\n=== Claim Details ===")
    for claim in claims:
        print("-" * 35)
        for k, v in claim.items():
            print(f"{k}: {v}")
    print("-" * 35)
    print("End of report.\n")


# --- Add new claim ---
def add_claim():
    print("\n=== Add New Claim ===")
    try:
        claim_id = int(input("Enter Claim ID: "))
        name = input("Enter Policy Holder Name: ")
        policy_no = input("Enter Policy Number: ")
        claim_amount = float(input("Enter Claim Amount: "))
        policy_limit = float(input("Enter Policy Limit: "))
        claim_type = input("Enter Claim Type (Accident/Theft/Hospitalization): ")
        days = int(input("Enter Days Since Policy Start: "))
        last_year = int(input("Enter Claims made Last Year: "))

        flagged, reason = check_suspicious(claim_amount, policy_limit, last_year, days)

        new_claim = {
            "Claim ID": claim_id,
            "Name": name,
            "Policy No": policy_no,
            "Claim Amount": claim_amount,
            "Policy Limit": policy_limit,
            "Type": claim_type,
            "Days Since Policy Start": days,
            "Claims Last Year": last_year,
            "Flagged": flagged,
            "Reason": reason
        }

        claims.append(new_claim)
        print("\nClaim added successfully!")
        print(f"Flagged: {flagged}")
        print(f"Reason: {reason}\n")

    except ValueError:
        print("Invalid input. Please enter correct details.\n")


# --- Main menu ---
def main_menu():
    while True:
        print("1. View Claim Details")
        print("2. Add New Claim")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_claims()
        elif choice == "2":
            add_claim()
        elif choice == "3":
            print("Thank you for using Insurance Claim Tracker.")
            break
        else:
            print("Invalid option. Try again.\n")


# --- Main program ---
if __name__ == "__main__":
    print("Starting program...\n")
    while not login():
        pass
    main_menu()
