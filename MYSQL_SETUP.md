# MySQL Setup Guide

## Step 1: Install MySQL Connector

```bash
python -m pip install mysql-connector-python
```

## Step 2: Configure Your Credentials

Open `config.py` and update with your MySQL details:

```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'your_username',      # Change this
    'password': 'your_password',  # Change this
    'database': 'expense_tracker'
}
```

## Step 3: Make Sure MySQL is Running

- Start your MySQL server (XAMPP, WAMP, or MySQL service)
- The program will automatically create the database and table

## Step 4: Run the Program

```bash
python expense\main.py
```

## What Changed from SQLite?

- SQLite: File-based database (expenses.db)
- MySQL: Server-based database (requires MySQL running)

## SQL Differences (Minor):

- Placeholders: `?` → `%s`
- Auto increment: `AUTOINCREMENT` → `AUTO_INCREMENT`
- Data types: `TEXT` → `VARCHAR`, `REAL` → `DECIMAL`
- Date functions: `LIKE` → `YEAR()`, `MONTH()`

Your SQL knowledge works perfectly with MySQL!
