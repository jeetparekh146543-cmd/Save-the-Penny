"""Core logic for the Save the Penny personal expense tracker."""

from datetime import date
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")
DATA_FILE = "expenses.csv"
COLUMNS = ["date", "amount", "category", "note"]

class ExpenseTracker:
    def __init__(self, monthly_budget):
        if monthly_budget <= 0:
            raise ValueError("Monthly budget must be greater than zero.")
        self.monthly_budget = float(monthly_budget)
        self.expenses = []  # list of dictionaries

    def add_expense(self, amount, category, note):
        if amount <= 0:
            raise ValueError("Expense amount must be greater than zero.")
        if category not in CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(CATEGORIES)}")
        self.expenses.append({
            "date": date.today().isoformat(),
            "amount": float(amount),
            "category": category,
            "note": note
        })

    def load_expenses(self, filename=DATA_FILE):
        path = Path(filename)
        if not path.exists():
            print(f"No saved file found ({filename}). Starting with no expenses.")
            return
        try:
            df = pd.read_csv(path)
            for column in COLUMNS:
                if column not in df.columns:
                    raise ValueError(f"CSV is missing required column: {column}")
            loaded = []
            for _, row in df.iterrows():
                amount = float(row["amount"])
                category = str(row["category"])
                if amount <= 0 or category not in CATEGORIES:
                    print("Skipping an invalid row in the CSV file.")
                    continue
                loaded.append({
                    "date": str(row["date"]),
                    "amount": amount,
                    "category": category,
                    "note": "" if pd.isna(row["note"]) else str(row["note"])
                })
            self.expenses = loaded
            print(f"Loaded {len(self.expenses)} expense(s) from {filename}.")
        except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError, ValueError) as error:
            print(f"Could not load expenses: {error}")

    def save_expenses(self, filename=DATA_FILE):
        try:
            pd.DataFrame(self.expenses, columns=COLUMNS).to_csv(filename, index=False)
        except OSError as error:
            print(f"Could not save expenses: {error}")

    def total_spent(self):
        return sum(item["amount"] for item in self.expenses)

    def money_left(self):
        return self.monthly_budget - self.total_spent()

    def budget_used_percent(self):
        return (self.total_spent() / self.monthly_budget) * 100

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        print("\nDate         Amount     Category   Note")
        print("-" * 55)
        for item in self.expenses:
            print(f'{item["date"]:<12} {item["amount"]:>8.2f}   {item["category"]:<9} {item["note"]}')

    def show_summary(self):
        print(f"Total spent : {self.total_spent():.2f}")
        print(f"Money left  : {self.money_left():.2f}")
        print(f"Budget used : {self.budget_used_percent():.1f}%")

    def show_mood(self):
        used = self.budget_used_percent()
        if used < 50:
            mood, message = "Happy", "Great going!"
        elif used < 80:
            mood, message = "Okay", "Keep an eye on it."
        elif used <= 100:
            mood, message = "Worried", "Slow down!"
        else:
            mood, message = "Broke", "Piggy is empty!"
        print(f"Piggy is {mood}: {message}")

    def earned_badges(self):
        badges = []
        count = len(self.expenses)
        if count >= 1:
            badges.append("First Step")
        if count >= 10:
            badges.append("Record Keeper")
        if count >= 10 and self.budget_used_percent() < 80:
            badges.append("Smart Saver")
        return badges

    def show_badges(self):
        badges = self.earned_badges()
        print("Badges:", ", ".join(badges) if badges else "No badges earned yet.")

    def create_pie_chart(self, filename="output/spending_by_category.png"):
        if not self.expenses:
            print("Add expenses before creating a pie chart.")
            return
        df = pd.DataFrame(self.expenses)
        totals = df.groupby("category")["amount"].sum()
        Path(filename).parent.mkdir(parents=True, exist_ok=True)
        plt.figure(figsize=(7, 6))
        plt.pie(totals.values, labels=totals.index, autopct="%1.1f%%", startangle=90)
        plt.title("Monthly Spending by Category")
        plt.tight_layout()
        plt.savefig(filename)
        plt.close()
        print(f"Pie chart saved to {filename}.")
