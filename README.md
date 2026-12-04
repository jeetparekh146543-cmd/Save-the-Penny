# Save the Penny — Personal Expense Tracker

A menu-driven Python expense tracker with a virtual pet named **Piggy**. Piggy's mood reflects the percentage of the monthly budget spent.

## Features
- Add expenses with amount, category, note, and today's date
- Display expenses, total spent, money left, and budget usage
- Piggy mood levels: Happy, Okay, Worried, and Broke
- Badges: First Step, Record Keeper, and Smart Saver
- Category spending pie chart
- CSV persistence using Pandas

## Requirements
- Python 3.9+
- Pandas
- Matplotlib

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```

Enter a monthly budget greater than zero. The app loads `expenses.csv` if it exists; otherwise it starts with an empty expense list. Choose **0** to save and exit.

## Categories
Food, Travel, Study, Fun, Other.

## CSV format
`expenses.csv` contains one month's records with columns: `date, amount, category, note`. The supplied CSV is sample data; replace it or clear its rows before tracking your own month.

## Screenshots
See the `screenshots/` folder for example menu/output and pie chart captures. These are illustrative examples; capture fresh screenshots from your own run if your assignment requires proof of execution.

## Project files
- `main.py` — menu and input validation
- `piggy_tracker.py` — `ExpenseTracker` class and expense logic
- `expenses.csv` — sample saved expenses
- `output/` — generated chart output
- `screenshots/` — illustrative screenshots
