import sqlite3
import bcrypt
from datetime import datetime

def create_connection():
    """Create database connection"""
    conn = sqlite3.connect('expense_tracker.db', check_same_thread=False)
    return conn

def create_tables():
    """Create all necessary tables"""
    conn = create_connection()
    cursor = conn.cursor()

    # Users table with hashed passwords
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Expenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Budgets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            monthly_budget REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()

# User operations
def create_user(username, password, email=None):
    """Create a new user with hashed password"""
    try:
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)',
            (username, password_hash, email)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        return None  # Username already exists

def authenticate_user(username, password):
    """Authenticate user with username and password"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()

    if user and bcrypt.checkpw(password.encode('utf-8'), user[1]):
        return user[0]  # Return user_id
    return None

def get_user_by_id(user_id):
    """Get user information by ID"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT username, email FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

# Expense operations
def add_expense(user_id, amount, category, description, date):
    """Add a new expense"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO expenses (user_id, amount, category, description, date) VALUES (?, ?, ?, ?, ?)',
        (user_id, amount, category, description, date)
    )
    conn.commit()
    expense_id = cursor.lastrowid
    conn.close()
    return expense_id

def get_expenses(user_id, limit=None, offset=0):
    """Get all expenses for a user"""
    conn = create_connection()
    cursor = conn.cursor()
    if limit:
        cursor.execute(
            'SELECT id, amount, category, description, date FROM expenses WHERE user_id = ? ORDER BY date DESC LIMIT ? OFFSET ?',
            (user_id, limit, offset)
        )
    else:
        cursor.execute(
            'SELECT id, amount, category, description, date FROM expenses WHERE user_id = ? ORDER BY date DESC',
            (user_id,)
        )
    expenses = cursor.fetchall()
    conn.close()
    return expenses

def update_expense(expense_id, amount, category, description, date):
    """Update an existing expense"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE expenses SET amount = ?, category = ?, description = ?, date = ? WHERE id = ?',
        (amount, category, description, date, expense_id)
    )
    conn.commit()
    conn.close()

def delete_expense(expense_id):
    """Delete an expense"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    conn.close()

def search_expenses(user_id, start_date=None, end_date=None, category=None, min_amount=None, max_amount=None):
    """Search and filter expenses"""
    conn = create_connection()
    cursor = conn.cursor()

    query = 'SELECT id, amount, category, description, date FROM expenses WHERE user_id = ?'
    params = [user_id]

    if start_date:
        query += ' AND date >= ?'
        params.append(start_date)
    if end_date:
        query += ' AND date <= ?'
        params.append(end_date)
    if category:
        query += ' AND category = ?'
        params.append(category)
    if min_amount is not None:
        query += ' AND amount >= ?'
        params.append(min_amount)
    if max_amount is not None:
        query += ' AND amount <= ?'
        params.append(max_amount)

    query += ' ORDER BY date DESC'

    cursor.execute(query, params)
    expenses = cursor.fetchall()
    conn.close()
    return expenses

# Budget operations
def set_budget(user_id, monthly_budget):
    """Set or update monthly budget"""
    conn = create_connection()
    cursor = conn.cursor()
    # First, check if budget exists
    cursor.execute('SELECT id FROM budgets WHERE user_id = ?', (user_id,))
    existing = cursor.fetchone()

    if existing:
        cursor.execute('UPDATE budgets SET monthly_budget = ? WHERE user_id = ?', (monthly_budget, user_id))
    else:
        cursor.execute('INSERT INTO budgets (user_id, monthly_budget) VALUES (?, ?)', (user_id, monthly_budget))

    conn.commit()
    conn.close()

def get_budget(user_id):
    """Get user's monthly budget"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT monthly_budget FROM budgets WHERE user_id = ?', (user_id,))
    budget = cursor.fetchone()
    conn.close()
    return budget[0] if budget else 0

# Analytics functions
def get_monthly_expenses(user_id, year, month):
    """Get total expenses for a specific month"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT SUM(amount) FROM expenses WHERE user_id = ? AND strftime('%Y', date) = ? AND strftime('%m', date) = ?",
        (user_id, str(year), str(month).zfill(2))
    )
    total = cursor.fetchone()[0] or 0
    conn.close()
    return total

def get_category_expenses(user_id, start_date=None, end_date=None):
    """Get expenses grouped by category"""
    conn = create_connection()
    cursor = conn.cursor()

    query = "SELECT category, SUM(amount) FROM expenses WHERE user_id = ?"
    params = [user_id]

    if start_date:
        query += " AND date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND date <= ?"
        params.append(end_date)

    query += " GROUP BY category ORDER BY SUM(amount) DESC"

    cursor.execute(query, params)
    categories = cursor.fetchall()
    conn.close()
    return categories

def get_weekly_expenses(user_id, weeks=4):
    """Get weekly expense totals for the last n weeks"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT strftime('%Y-%W', date) as week, SUM(amount)
        FROM expenses
        WHERE user_id = ?
        GROUP BY week
        ORDER BY week DESC
        LIMIT ?
    ''', (user_id, weeks))
    weekly = cursor.fetchall()
    conn.close()
    return weekly

# Initialize database
create_tables()