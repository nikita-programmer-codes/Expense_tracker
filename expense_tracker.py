#Expense tracker project 

import sqlite3

class Tracker():
    def __init__(self):
        self.conn = sqlite3.connect('tracker.db')
        self.cursor = self.conn.cursor()
        
    def create_table(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date DATE,
        category TEXT,
        description TEXT,
        amount FLOAT
        )
        ''')
        
#×××××

    def add_expenses(self):
        date = input('Enter date: ')
        category  = input('Enter category of expense: ')
        description = input('Enter description: ')
        amount = float(input('Enter amount: '))
        
        self.cursor.execute('''
        INSERT INTO expenses
        (date,category,description,amount)
        VALUES
        (?,?,?,?)
        ''',(date,category,description,amount))
        
        self.conn.commit()
        print('Expenses added.')
        
#×××××
        
    def view_expenses(self):
        self.cursor.execute(
        "SELECT * FROM expenses;"
        )
        expenses = self.cursor.fetchall()
        
        if not expenses:
            print('No expenses found.')
        else:
            for expense in expenses:
                self.display_expense(expense)           
            
            
#××××××

    def delete_expenses(self):
        try:
            id = int(input('Enter ID: '))
        except ValueError :
            print('Invalid input')
            return 
        
        self.cursor.execute('''
        SELECT* FROM expenses 
        WHERE id = ? 
        ''',(id,))
        
        expense = self.cursor.fetchone()
        
        
        if expense:
            print('Are you sure you want to delete this? ')
            confirm = input('Enter (yes/no): ').lower()
            if confirm == 'yes':
                self.cursor.execute('''
                DELETE  FROM expenses
                WHERE id = ? 
                ''',(id,))
                
                print('DELETED expense successfully.')
                
            else:
                print("Okay i won't delete data.")
                
                
        else:
            print('No such expenses found.')
            
        self.conn.commit()
   
        
#××××
    def display_expense(self, expense):
        
        
        print(f"ID: {expense[0]}")
        print(f"DATE: {expense[1]}")
        print(f"CATEGORY: {expense[2]}")
        print(f"DESCRIPTION: {expense[3]}")
        print(f"AMOUNT: {expense[4]}")
      
#×××××

    def search_expenses(self):
        
        print('1.Search by ID')
        print('2.Search by DATE')
        print('3.Search by CATEGORY')
        print('4.Search by AMOUNT')
        print('5.Back ')
        
        while True :
            try:
                choice = int(input('Enter choice: '))
            except ValueError :
                print('please Enter valid data.')
                continue 
        
            if choice == 1:
                
                id = int(input('Enter ID: '))
            
                self.cursor.execute('''
                SELECT * FROM expenses 
                WHERE id = ?
                ''',(id,))
            
                expense = self.cursor.fetchone()
            
                if not expense:
                    print('No expense found ')
                else:
                    self.display_expense(expense)
                
            elif choice == 2:
                date = input('Enter DATE: ')
            
                self.cursor.execute('''
                SELECT * FROM expenses 
                WHERE date = ?
                ''',(date,))
            
                expenses = self.cursor.fetchall()
            
                if not expenses:
                    print('No expense found ')
                else:
                    for expense in expenses:
                        self.display_expense(expense)                                                 
            elif choice == 3:
                category = input('Enter category: ')
            
             
                self.cursor.execute('''
                SELECT * FROM expenses
                WHERE category= ? 
                ''',(category,))
            
                expenses =   self.cursor.fetchall()
            
                if not expenses:
                    print('No expense found ')
                else:
                     for expense in expenses:
                         self.display_expense(expense)               
             
            elif choice == 4:
                amount = float(input('Enter amount: '))
       
                self.cursor.execute('''
                SELECT * FROM expenses 
                WHERE amount = ?
                ''',(amount,))
        
                expenses = self.cursor.fetchall()
            
                if not expenses:
                    print('No expense found ')
                else:
                    for expense in expenses:
                        self.display_expense(expense)  

            elif choice == 5:
                break 
                                
            else:
                print('Invalid choice')                                                  
#××××

    def total_spending(self):
        self.cursor.execute('''
        SELECT SUM(amount) 
        FROM expenses
        ''')
        
        total = self.cursor.fetchone()
        amount = total[0]
        
 
        if amount is None:
            print('Total spending : 0')
        else:
            print('Total spending : ',amount)         
            
#××××
    def highest_expense(self):
        
        self.cursor.execute('''
        SELECT MAX(amount)
        FROM expenses;
        ''')
        
        highest = self.cursor.fetchone()
        
        amount = highest[0]
           
        if amount is None:
            print('There is no expenses.')
        else:
            print('Highest expense : ',amount)
                                  
#××××
    def lowest_expense(self):
        
        self.cursor.execute('''
        SELECT MIN(amount)
        FROM expenses
        ''')
        
        lowest = self.cursor.fetchone()
        
        amount = lowest[0]   
        if amount is None:
            print('There is no expenses')
        else:
            print('Lowest expense : ',amount)
            
#×××××
    def category_report(self): 
     
        self.cursor.execute('''
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ''')
        report = self.cursor.fetchall()
        if not report:
            print('No category report available.')
       
        else:
            for item in report :
                print(f"{item[0]} : ₹{item[1]:.2f}")
           
         
#××××
    def monthly_report(self):
        self.cursor.execute('''
        SELECT strftime('%Y', date),
                        strftime('%m', date),
                        SUM(amount)     
        FROM expenses
        GROUP BY strftime('%Y', date),
                             strftime('%m', date)
        ORDER BY strftime('%Y', date) DESC,
         strftime('%m', date) DESC
        ''')
        
        reports = self.cursor.fetchall()
         
        if not reports :
            print('No expense found in report')
            return
            
        months = [
    "January", "February", "March", "April", "May", "June", "July", "August","September","October", "November", "December"]  
                
        for report in reports:
            year = report[0]
            month = report[1]
            total = report[2]
            
            month_number = int(month)  
            month_name = months[month_number -1]   
            print(f"{month_name} {year} : ₹{total:.2f}") 
            
#××××
    def current_month_report(self): 
        print('××× CURRENT MONTH REPORT ×××')
        self.cursor.execute('''
        SELECT category, SUM(amount)
        FROM expenses
        WHERE strftime('%Y', date) = strftime('%Y', 'now') 
        AND strftime('%m', date) = strftime('%m', 'now')
        GROUP BY category 
        ''')
        
        current = self.cursor.fetchall()
        if not current:
            print('No expenses found for this month.')
        else:
            for item in current:
                print(item[0], ':', f'₹{item[1]:.2f}')
                                                                                                                                                                                                               
#×××××
    def update_expense(self):
        self.cursor.execute('''
        SELECT * FROM expenses ;
        ''')
        expenses = self.cursor.fetchall()
        
        if not expenses:
            print('No expenses found.')
            return
        
        for expense in expenses :
            self.display_expense(expense)
        print()
            
        id = int(input('Enter ID: ')) 
        
        self.cursor.execute('''
        SELECT * FROM expenses 
        WHERE id = ?
        ''',(id,))
        
        ans = self.cursor.fetchone()
                    
        if not ans:
            print('No such ID found in data.')
            return
            
        print()
        self.display_expense(ans)
            
        
        date = input("Enter new date (Enter to keep): ")
        if date == "":
            date = ans[1]
        print()
        
        #××××
            
        category = input("Enter new category (Enter to keep): ")
        if category == "":
            category = ans[2]
        print()
        
        #××××
        
            
        description = input("Enter new description (Enter to keep): ")
        if description == "":
            description  = ans[3]
        print()
        
        #××××
            
        amount = (input("Enter new amount (Enter to keep): "))
        if amount == "":
            amount = ans[4]
        else:
            amount = float(amount)
        print()
     
#××××
           
        self.cursor.execute('''
        UPDATE expenses
        SET date = ? , category  = ?, description  = ?, amount = ?
        WHERE id = ?
        ''',(date, category, description, amount,id))
      
        print('Expense Updated successfully')
        self.conn.commit()
            
#×××
    def set_monthly_budget(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS budget (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        year INTEGER,
        month INTEGER,
        budget_amount REAL,
        UNIQUE (year, month)
        )
        ''')   

        print('××× SET MONTHLY BUDGET ×××')
        print()
        
        
        try:
            year = int(input('Enter the year: '))
            month = int(input('Enter the month: '))
            budget_amount = float(input('Enter the budget: '))
        except ValueError :
            print('Invalid input')
            return 
             
        print()
        if (year <= 0):
            print('Invalid year,try again')
            return 
            
        if (month < 1 or month > 12):
            print('Invalid month ')
            return 
            
        if (budget_amount < 0):
            print('budget should not be less than 0.')
            return 
            
        self.cursor.execute('''
        SELECT * FROM budget
        WHERE year = ? AND month = ?
        ''',(year, month))
        
        budget = self.cursor.fetchone()
        
        if not budget:
            self.cursor.execute('''
            INSERT INTO budget (year, month, budget_amount)
            VALUES(?,?,?)
            ''',(year, month, budget_amount))
            
        else:
            self.cursor.execute('''
            UPDATE budget
            SET budget_amount = ?
            WHERE year = ? AND month = ?
            ''',(budget_amount, year, month ))
        
        self.conn.commit()
        print("Budget saved successfully!")
       
#×××

    def budget_vs_monthly_report(self):
        year = int(input('Enter year: '))
        month = int(input('Enter month: '))
        
        self.cursor.execute('''
        SELECT budget_amount, SUM(amount) as spent 
        FROM budget
        LEFT JOIN expenses
        ON CAST(strftime('%Y',date) AS integer)= budget.year 
        AND CAST(strftime ('%m',date) AS integer) = budget.month
        WHERE budget.year = ? AND budget.month = ? 
        GROUP BY budget.year, budget.month
        ''',(year, month))
        
        report = self.cursor.fetchone()
        
        
        if not report:
            print('No budget exists for this year/month.')
        else:
            budget_amount = report[0]
            spent = report[1]
            
            if spent is None:
                spent = 0
                print('First do some expense.')
                return 
                
            remaining = budget_amount - spent 
            
            print('Amount: ',budget_amount)
            print('Spent: ',spent)
            print('Remaining: ',remaining)
        
            if remaining == 0:
                print('Budget completely used')
            elif remaining > 0:
                print('Budget is still within limit')
            else:
                print('Budget exceeded by', abs(remaining))            
                   
       
#×××××××××× ADVANCE FEATURE ×××××××××

    def recurring_expenses_management(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS recurring(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        amount FLOAT,
        day_of_month INTEGER
        )
        ''')

#✓✓✓
    def recurring_expenses_menu(self):
        while True :
            print('××× RECURRING EXPENSES MENU ×××')

            print('1. Add Recurring Expense')
            print('2. View Recurring Expenses')
            print('3. Delete Recurring Expense')
            print('4. Update Recurring Expense')
            print('5. Back')
    
#✓✓✓
            choice = input('Enter the choice: ')
       
          
            if choice == '1':
                self.add_recurring_expenses()
            elif choice == '2':
                self.view_recurring_expenses()
            elif choice == '3':
                self.delete_recurring_expenses()
            elif choice == '4':
                self.update_recurring_expenses()
            elif choice == '5':
                break
            else:
                print('Invalid choice ')                      
      
    def add_recurring_expenses(self):
        category = input('Enter category: ')
        description = input('Enter description: ')
        try:
            amount = float(input('Enter amount: '))
        except ValueError :
            print('please Enter correct amount')
            return
            
        if amount <= 0:
            print("Amount can't be negative")
            return 
            
        try:
            day_of_month = int(input('Enter day of month of expense: '))
        except ValueError :
            print('please Enter valid date')
            return 
        if day_of_month < 1 or day_of_month > 31:
            print('Day must be between 1 and 31.')
            return        
        
        self.cursor.execute('''
        INSERT INTO recurring
        (category, description, amount, day_of_month)
        VALUES(?,?,?,?)
        ''',(category, description, amount ,day_of_month))
        
        self.conn.commit()
        print('Added expenses successfully.')

#✓✓✓    
                             
    def view_recurring_expenses(self):
        self.cursor.execute('''
        SELECT * FROM recurring;
        ''')
        views = self.cursor.fetchall()
        if not views:
            print('No recurring expenses found ')
        else:
            for view in views:
                print(view)        
                
#✓✓✓       
     
    def delete_recurring_expenses(self):
        try:
            recurring_id = int(input('Enter recurring expenses ID: ',))
        except ValueError :
            print('Invalid input')
            return 
        
        self.cursor.execute('''
        DELETE FROM recurring
        WHERE id = ?
        ''',(recurring_id,))
        
        self.conn.commit()
        
        if self.cursor.rowcount > 0:
            print('Deleted recurring expenses successfully.')
        else:
            print('Recurring expense not found.')

