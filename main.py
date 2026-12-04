from piggy_tracker import ExpenseTracker, CATEGORIES, DATA_FILE

def get_positive_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Please enter an amount greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid amount. Please enter a number.")

def main():
    print("===== SAVE THE PIGGY =====")
    budget = get_positive_number("Enter monthly budget: ")
    tracker = ExpenseTracker(budget)
    tracker.load_expenses()

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            amount = get_positive_number("Enter amount: ")
            print("Categories:", ", ".join(CATEGORIES))
            category = input("Enter category: ").strip().title()
            if category not in CATEGORIES:
                print("Wrong category. Choose one of the listed categories.")
                continue
            note = input("Enter note: ").strip()
            tracker.add_expense(amount, category, note)
            print("Expense added.")

        elif choice == "2":
            tracker.show_expenses()

        elif choice == "3":
            tracker.show_summary()

        elif choice == "4":
            tracker.show_mood()

        elif choice == "5":
            tracker.show_badges()

        elif choice == "6":
            tracker.create_pie_chart()

        elif choice == "0":
            tracker.save_expenses()
            print(f"Expenses saved to {DATA_FILE}. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 0 to 6.")

if __name__ == "__main__":
    main()
