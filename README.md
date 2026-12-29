Expense Tracker System

A Python-based Expense Tracker application built using SQLite.
This project helps users manage their daily expenses,
analyse spending patterns, set monthly budgets,
and manage recurring expenses through a menu-driven command-line interface.

Features

1. Expense Management

- Add Expenses: Record expenses with date, category, description, and amount.
- View Expenses: Display all recorded expenses.
- Update Expenses: Modify existing expense details while keeping unchanged fields.
- Delete Expenses: Delete an expense after confirmation.

2. Search Expenses

Search recorded expenses using:

- Expense ID
- Date
- Category
- Amount

3. Expense Reports and Analysis

- Total Spending: Calculate the total amount spent.
- Highest Expense: Find the highest recorded expense.
- Lowest Expense: Find the lowest recorded expense.
- Category-wise Report: Calculate total spending for each category using SQL aggregation.
- Monthly Report: Display monthly spending grouped by year and month.
- Current Month Report: Display category-wise expenses for the current month.

4. Monthly Budget Management

- Set a monthly spending budget.
- Update an existing budget for a particular month.
- Compare the monthly budget against actual expenses.
- Calculate remaining budget or the amount by which the budget has been exceeded.

5. Recurring Expense Management

- Add recurring expense records.
- View recurring expenses.
- Update recurring expense details.
- Delete recurring expenses.
- Specify a scheduled day of the month for each recurring expense.

6. Automatic Recurring Expense Generation

- Generate recurring expenses when their scheduled day has arrived.
- Check existing expense records to avoid generating exact duplicate entries.
- Save generated expenses in the main expenses table.

Technologies Used

- Python: Application logic and menu-driven functionality.
- SQLite: Database management and persistent data storage.
- SQL: CRUD operations, filtering, aggregate functions, grouping, and table joins.
- Python Libraries: "sqlite3", "datetime", and "calendar".

Database Structure

The application uses SQLite and manages three tables:

Table     | Purpose
"expenses"| Stores individual expense records.
"budget". | Stores monthly budget amounts.
"recurring"| Stores recurring expense details and scheduled days.

Expenses Table

- "id" – Unique expense ID (Primary Key).
- "date" – Expense date.
- "category" – Expense category.
- "description" – Expense description.
- "amount" – Expense amount.

Budget Table

- "id" – Unique budget ID (Primary Key).
- "year" – Budget year.
- "month" – Budget month.
- "budget_amount" – Monthly budget amount.

A UNIQUE constraint on year and month prevents multiple budget records for the same month.

Recurring Table

- "id" – Unique recurring expense ID (Primary Key).
- "category" – Expense category.
- "description" – Expense description.
- "amount" – Recurring expense amount.
- "day_of_month" – Scheduled day for the expense.

How to Run the Project

Prerequisites

- Python 3.x
- SQLite (included with Python through the "sqlite3" module).

Steps

1. Clone this repository:
   
   git clone <your-repository-url>

2. Navigate to the project directory:
   
   cd <repository-folder>

3. Run the Python file:
   
   python "expense tracker system.py"

4. Follow the menu displayed in the terminal and enter your choices to manage expenses.

Note: The SQLite database file "tracker.db" is created automatically when the application runs.

Concepts Practised

This project helped me apply and strengthen my understanding of:

- Python OOP and classes.
- Functions and modular programming.
- Exception handling using "try-except".
- SQLite database connectivity.
- SQL CRUD operations.
- Parameterized SQL queries.
- SQL aggregate functions: "SUM()", "MAX()", and "MIN()".
- "GROUP BY" and "ORDER BY".
- SQL "LEFT JOIN".
- Date and time handling.
- Database constraints and data validation.

Future Improvements

- Develop a graphical user interface.
- Add more advanced spending analytics.
- Improve input validation and error handling.
- Add expense filtering by custom date ranges.
- Introduce automated recurring expense generation without requiring manual execution.

Author

Nikita Singh

A Python and SQL project developed as part of my journey in learning programming, database management, and practical software development.
