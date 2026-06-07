import sqlite3 
import datetime

conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL,
        category TEXT,
        description TEXT,
        date TEXT
    )
''')
conn.commit()

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")
    date = datetime.date.today()
    cursor.execute('''
    INSERT INTO expenses (amount, category, description, date)
    VALUES (?, ?, ?, ?)
    ''', (amount, category, description, date))
    conn.commit()
    
    
def view_expenses():
    cursor.execute('SELECT * FROM expenses')
    expenses = cursor.fetchall()
    for expense in expenses:
        print(expense)

def delete_expense(expense):
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense,))
    conn.commit()
    print(f'Expense with ID {expense} deleted.')

def total_expenses():
    cursor.execute('SELECT SUM(amount) FROM expenses')
    total = cursor.fetchone()[0]
    print(f'Total expenses: {total}')

def view_by_category():
    category = input("Enter category: ")
    cursor.execute('SELECT * FROM expenses WHERE category = ?', (category,))
    expenses = cursor.fetchall()
    for expense in expenses:
        print(expense)


while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expenses")
    print("5. View by Category")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        expense_id = int(input("Enter expense ID to delete: "))
        delete_expense(expense_id)
    elif choice == '4':
        total_expenses()
    elif choice == '5':
        view_by_category()
    elif choice == '6':
        break
    else:
        print("Invalid choice. Please try again.")

conn.close()