# Expense Tracker

A Python-based desktop Expense Tracker application for managing daily income and expenses. The project uses Tkinter for the user interface and SQLite for secure local data storage.

## Features

- Add, update, delete, search, and view income/expense records
- Categorize records as Income or Expense
- Manage custom categories
- Track monthly budget, spending, and remaining balance
- View dashboard totals for income, expenses, and balance
- Generate monthly expense-by-category reports
- Store data locally using SQLite
- Input validation and exception handling
- Modular Python project structure

## Technologies Used

- Python
- Tkinter
- SQLite
- SQL
- Object-Oriented Programming concepts
- Modular programming

## Project Structure

```text
Expense-Tracker/
├── main.py
├── database.py
├── transaction.py
├── category.py
├── budget.py
├── reports.py
├── utils.py
├── seed_data.py
├── expense_tracker.db
├── requirements.txt
├── README.md
├── FLOWCHART.md
├── VIVA_QUESTIONS.md
└── screenshots/
```

## Installation

1. Install Python 3.10 or newer.
2. Open a terminal inside the project folder.
3. Initialize the database:

```bash
python database.py
```

4. Optional: insert demo data:

```bash
python seed_data.py
```

5. Run the application:

```bash
python main.py
```

## Database Tables

### categories

Stores category names and whether they belong to Income or Expense.

### transactions

Stores date, type, category, amount, note, and creation time for every financial record.

### budgets

Stores monthly budget limits and supports budget tracking reports.

## Resume Description

Developed a Python-based Expense Tracker application to manage daily income and expenses efficiently. Implemented CRUD operations using SQLite for secure data storage, enabling users to add, update, delete, and view financial records. Incorporated expense categorization, monthly summary reports, and budget tracking to help users monitor spending habits. Applied Object-Oriented Programming, exception handling, and modular programming principles to build a reliable and user-friendly application.

## Future Scope

- Add login system
- Export reports to PDF or Excel
- Add charts for spending trends
- Add recurring transactions
- Add cloud backup support
