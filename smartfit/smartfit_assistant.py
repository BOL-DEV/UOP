# ==========================================================
# Project: SmartFit Decision-Making Assistant
# Description: Automated membership recommendation and pricing system
# ==========================================================

print("--- Welcome to SmartFit Decision-Making Assistant ---")

# Q1B: Basic Decision-Making Program (Age Categorization)
age = int(input("Enter your age: "))

if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif 18 <= age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")

# Q2: Using Logical Operators (Medical Safety Screening)
while True:
    has_medical = input("\nDo you have any medical conditions (yes/no)? ").strip().lower()
    if has_medical in ["yes", "no"]:
        break
    print("Invalid input. Please enter 'yes' or 'no'.")

if age >= 40 and has_medical == "yes":
    print("Medical clearance required before joining.")
elif age < 40 or has_medical == "no":
    print("You can proceed with registration.")

# Q3A & Q3B: Nested Conditionals & Logical Operators (Plans & Offers)
while True:
    membership_type = input("\nChoose a membership type (Basic/Premium): ").strip().capitalize()
    if membership_type in ["Basic", "Premium"]:
        break
    print("Invalid membership type. Please select either 'Basic' or 'Premium'.")

if membership_type == "Basic":
    while True:
        pt_choice = input("Do you want personal training (yes/no)? ").strip().lower()
        if pt_choice in ["yes", "no"]:
            break
        print("Invalid input. Please enter 'yes' or 'no'.")

    if pt_choice == "yes":
        print("Basic plan with personal training: $45 per month.")
    elif pt_choice == "no":
        print("Basic plan: $30 per month.")
        print("Consider upgrading to Premium for more benefits!")

elif membership_type == "Premium":
    print("Premium plan: $60 per month.")

    if age < 30:
        print("You qualify for a youth discount! 10% off your plan.")
    if has_medical == "yes":
        print("We recommend a free consultation before starting.")
