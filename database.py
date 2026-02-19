import sqlite3
from datetime import datetime

class ExpenseDatabase:
    def __init__(self, db_name='expenses.db'):
        """Initialize database connection"""
        self.db_name = db_name
        self.create_table()
    
    def get_connection(self):
        """Create and return database connection"""
        return sqlite3.connect(self.db_name)
    
    def create_table(self):
        """Create expenses table if it doesn't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                amount REAL NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
        print("Database initialized successfully!")
    
    def add_expense(self, date, category, description, amount):
        """Add a new expense to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        ''', (date, category, description, amount))
        
        conn.commit()
        expense_id = cursor.lastrowid
        conn.close()
        return expense_id
    
    def get_all_expenses(self):
        """Fetch all expenses from database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
        expenses = cursor.fetchall()
        
        conn.close()
        return expenses
    
    def get_expenses_by_month(self, year, month):
        """Get expenses for a specific month"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Format: YYYY-MM
        month_pattern = f"{year}-{month:02d}%"
        
        cursor.execute('''
            SELECT * FROM expenses 
            WHERE date LIKE ?
            ORDER BY date DESC
        ''', (month_pattern,))
        
        expenses = cursor.fetchall()
        conn.close()
        return expenses
    
    def get_expenses_by_category(self, category):
        """Get all expenses for a specific category"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM expenses 
            WHERE category = ?
            ORDER BY date DESC
        ''', (category,))
        
        expenses = cursor.fetchall()
        conn.close()
        return expenses
