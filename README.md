# Expense Tracker 💰

## What it does

This is a simple Expense Tracker built with Python and SQLite. It allows users to add expenses, view all expenses, delete expenses, calculate total spending, and filter expenses by category.

## Technologies Used

* Python
* SQLite3
* Datetime Module

## Features

* Add new expenses
* View all recorded expenses
* Delete an expense using its ID
* Calculate total expenses
* View expenses by category
* Store data permanently using SQLite database

## How to Run

1. Install Python on your computer.
2. Save the code as `expense_tracker.py`.
3. Open a terminal in the project folder.
4. Run the program:

```bash
python expense_tracker.py
```

5. Choose an option from the menu and follow the instructions.

## Sample Output

```text
1. Add Expense
2. View Expenses
3. Delete Expense
4. Total Expenses
5. View by Category
6. Exit

Enter your choice: 1

Enter amount: 250
Enter category: Food
Enter description: Lunch
```

View Expenses:

```text
(1, 250.0, 'Food', 'Lunch', '2026-06-09')
```

Total Expenses:

```text
Total expenses: 250.0
```

## Database

The application automatically creates a SQLite database file named:

```text
expenses.db
```

All expense records are stored in this database.

## Future Improvements

* Update existing expenses
* Monthly expense reports
* Expense summaries with charts
* Export data to CSV or Excel

Created as a beginner Python project for learning SQLite and database operations.

