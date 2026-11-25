"""Payment and the sales overview (US-04, US-09)."""


def confirm_payment():
    """Ask until the answer is yes or no; return True for yes."""
    answer = input("Confirm payment? (yes/no): ").strip().lower()
    while answer != "yes" and answer != "no":
        print("Please answer yes or no.")
        answer = input("Confirm payment? (yes/no): ").strip().lower()
    return answer == "yes"