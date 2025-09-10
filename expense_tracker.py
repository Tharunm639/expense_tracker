import datetime

# A list to hold expense dictionaries. This list is in-memory and will be cleared
# when the program exits.
expenses = []

def add_expense():
    """
    Prompts the user for expense details and adds the entry to the expenses list.
    Handles basic input validation for the amount.
    """
    print("\n--- Add a New Expense ---")
    
    # Get the date from the user. Default to today's date if left blank.
    date_str = input("Enter date (YYYY-MM-DD, default is today): ")
    if not date_str:
        date = datetime.date.today()
    else:
        try:
            date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format. Using today's date.")
            date = datetime.date.today()

    while True:
        try:
            amount = float(input("Enter amount: $"))
            break
        except ValueError:
            print("Invalid input. Please enter a number for the amount.")
    
    category = input("Enter category (e.g., Food, Transport, Bills): ")
    description = input("Enter a brief description: ")

    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description,
        "timestamp": datetime.datetime.now()
    }
    expenses.append(expense)
    print("\nExpense added successfully!")

def view_expenses(filtered_expenses=None):
    """
    Displays all expenses or a filtered list of expenses in a formatted table.
    """
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    # Use the provided filtered list, otherwise use the full list
    expenses_to_display = filtered_expenses if filtered_expenses is not None else expenses

    if not expenses_to_display:
        print("\nNo expenses found for the selected criteria.")
        return

    print("\n--- All Expenses ---")
    for i, expense in enumerate(expenses_to_display, 1):
        print(f"{i}. Date: {expense['date']}")
        print(f"   Amount: ${expense['amount']:.2f}")
        print(f"   Category: {expense['category']}")
        print(f"   Description: {expense['description']}")
        print("   " + "-" * 20)

def filter_expenses():
    """
    Prompts the user to filter expenses by date or category and then displays the results.
    """
    print("\n--- Filter Expenses ---")
    filter_choice = input("Filter by (d)ate or (c)ategory? ").lower()
    
    filtered_list = []

    if filter_choice == 'd':
        date_str = input("Enter the date to filter by (YYYY-MM-DD): ")
        try:
            filter_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            for expense in expenses:
                if expense["date"] == filter_date:
                    filtered_list.append(expense)
        except ValueError:
            print("Invalid date format.")
            return
    elif filter_choice == 'c':
        category_str = input("Enter the category to filter by: ")
        for expense in expenses:
            if expense["category"].lower() == category_str.lower():
                filtered_list.append(expense)
    else:
        print("Invalid choice. Please choose 'd' or 'c'.")
        return

    view_expenses(filtered_list)

def calculate_total():
    """
    Calculates and displays the total expenses for a given period or category.
    """
    print("\n--- Calculate Total Expenses ---")
    total_choice = input("Calculate total for (a)ll time or (f)iltered? ").lower()
    
    expenses_to_sum = expenses
    total = 0.0

    if total_choice == 'f':
        print("\n--- Filter for Total Calculation ---")
        filter_choice = input("Filter by (d)ate or (c)ategory? ").lower()
        
        filtered_list = []
        if filter_choice == 'd':
            date_str = input("Enter the date to filter by (YYYY-MM-DD): ")
            try:
                filter_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
                for expense in expenses:
                    if expense["date"] == filter_date:
                        filtered_list.append(expense)
            except ValueError:
                print("Invalid date format. Returning to main menu.")
                return
        elif filter_choice == 'c':
            category_str = input("Enter the category to filter by: ")
            for expense in expenses:
                if expense["category"].lower() == category_str.lower():
                    filtered_list.append(expense)
        else:
            print("Invalid choice. Returning to main menu.")
            return
        
        expenses_to_sum = filtered_list

    for expense in expenses_to_sum:
        total += expense["amount"]

    if total_choice == 'f':
        print(f"\nTotal expenses for the selected filter: ${total:.2f}")
    else:
        print(f"\nTotal expenses for all time: ${total:.2f}")

def main():
    """
    The main function that runs the command-line interface loop.
    """
    print("Welcome to the Expense Tracker!")
    while True:
        print("\n--- Menu ---")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Calculate Total Expenses")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            filter_expenses()
        elif choice == '4':
            calculate_total()
        elif choice == '5':
            print("\nThank you for using the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
