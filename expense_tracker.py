
expenses = []

# Load previous expenses when the program starts
try:
    with open("expenses.txt", "r") as file:
        for line in file:
            date, reason, amount = line.strip().split(",")

            expense = {
                "date": date,
                "reason": reason,
                "amount": int(amount)
            }

            expenses.append(expense)

except FileNotFoundError:
    print("No Previous Expenses Found!")

# Save all current expenses to the file
def save_expenses():
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(
                expense["date"] + "," +
                expense["reason"] + "," +
                str(expense["amount"]) + "\n"
            )

# Main menu
while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")

    # Validate menu choice
    try:
        choice = int(input("Enter Your Choice: "))

    except ValueError:
        print("Invalid Choice! Enter numbers only.")
        continue

    # Add expense
    if choice == 1:
        date = input("Enter Date (YYYY-MM-DD): ")
        reason = input("Enter Expense Reason: ")

        try:
            amount = int(input("Enter Expense Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")

            else:
                expense = {
                    "date": date,
                    "reason": reason,
                    "amount": amount
                }

                expenses.append(expense)
                save_expenses()

                print("Expense Added Successfully!")

        except ValueError:
            print("Invalid Amount! Enter numbers only.")

    # View expenses
    elif choice == 2:
        if not expenses:
            print("No Expenses Available")

        else:
            for expense in expenses:
                print("--------------------")
                print("Date:", expense["date"])
                print("Reason:", expense["reason"])
                print("Amount:", expense["amount"])

    # Calculate total expenses
    elif choice == 3:
        if not expenses:
            print("No Expenses Available")

        else:
            total = 0

            for expense in expenses:
                total = total + expense["amount"]

            print("Total Expenses:", total)

    # Search expense by date and reason
    elif choice == 4:
        search_date = input("Enter Date to Search: ")
        search_reason = input("Enter Reason to Search: ")
        found = False

        for expense in expenses:
            if (expense["date"] == search_date and
                expense["reason"].lower() == search_reason.lower()):

                print("Expense Found!")
                print("Date:", expense["date"])
                print("Reason:", expense["reason"])
                print("Amount:", expense["amount"])

                found = True
                break

        if not found:
            print("Expense Not Found!")

    # Delete expense by date and reason
    elif choice == 5:
        delete_date = input("Enter Date to Delete: ")
        delete_reason = input("Enter Reason to Delete: ")
        found = False

        for expense in expenses:
            if (expense["date"] == delete_date and
                expense["reason"].lower() == delete_reason.lower()):

                expenses.remove(expense)
                save_expenses()

                print("Expense Deleted Successfully!")

                found = True
                break

        if not found:
            print("Expense Not Found!")

    # Exit
    elif choice == 6:
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid Choice! Please select 1-6.")
