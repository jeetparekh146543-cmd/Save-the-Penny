# Mini Project 3: Save the Penny

## Objective
To create a simple monthly expense tracker that stores expenses in a CSV file and uses a virtual pet, Piggy, to give feedback on budget usage.

## Concepts used
- `while` loop and `if-elif-else` menu
- List of dictionaries for expense records
- Tuple for fixed expense categories
- `ExpenseTracker` class and user-defined module
- `datetime.date` for recording today's date
- Pandas for CSV reading, writing, and grouping
- Matplotlib for the category pie chart
- Exception handling for invalid input and missing/invalid files

## Piggy mood rules
- Below 50%: Happy — Great going!
- 50% to below 80%: Okay — Keep an eye on it.
- 80% to 100%: Worried — Slow down!
- Above 100%: Broke — Piggy is empty!

## Badges
- First Step: at least one expense
- Record Keeper: at least ten expenses
- Smart Saver: at least ten expenses and less than 80% of the budget used

## How to execute
Install packages with `python -m pip install -r requirements.txt`, then run `python main.py`.

## Testing checklist
- Positive budget and expense amount
- Zero, negative, and non-numeric amounts
- Valid and invalid categories
- Empty expense list
- Missing CSV file
- Loading existing CSV data
- Each Piggy mood threshold
- Badge thresholds
- Pie chart with multiple categories
