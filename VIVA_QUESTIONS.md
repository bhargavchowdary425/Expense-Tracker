# Viva Questions and Answers

1. What is the aim of this project?
   - The aim is to help users record income, expenses, categories, budgets, and monthly summaries.

2. Which technologies are used?
   - Python, Tkinter, SQLite, SQL, and modular programming concepts.

3. Why did you use SQLite?
   - SQLite is lightweight, local, simple to set up, and suitable for desktop applications.

4. What is Tkinter?
   - Tkinter is Python's built-in GUI library for creating desktop applications.

5. What is CRUD?
   - CRUD means Create, Read, Update, and Delete.

6. Which CRUD operations are implemented?
   - The application allows users to add, view, update, delete, and search transactions.

7. What are categories used for?
   - Categories organize income and expenses, such as Salary, Food, Rent, and Transport.

8. How is budget tracking implemented?
   - The budgets table stores a monthly limit, and reports compare it with total monthly expenses.

9. How are monthly reports generated?
   - SQL queries filter transactions by month and calculate totals.

10. What is the role of `database.py`?
    - It creates tables, opens SQLite connections, and provides reusable query helpers.

11. What is the role of `transaction.py`?
    - It contains functions for adding, updating, deleting, and listing transactions.

12. What is the role of `reports.py`?
    - It calculates income, expenses, balance, and category-wise expense summaries.

13. What validation is used?
    - The system validates date format, month format, amount, and required text fields.

14. Why use modules?
    - Modules separate responsibilities and make the code easier to understand and maintain.

15. What is exception handling?
    - It catches errors and shows meaningful messages instead of stopping the application suddenly.

16. What is a primary key?
    - A primary key uniquely identifies each row in a table.

17. What is a foreign key?
    - A foreign key links records between tables, such as transactions and categories.

18. How can the project be improved?
    - It can include charts, login, PDF export, Excel export, and recurring transactions.

19. Is this a web application?
    - No. It is a local desktop application.

20. How do you run this project?
    - Run `python database.py`, optionally run `python seed_data.py`, then run `python main.py`.
