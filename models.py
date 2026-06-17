from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    id: int
    username: str
    email: Optional[str]
    created_at: datetime

@dataclass
class Expense:
    id: int
    user_id: int
    amount: float
    category: str
    description: Optional[str]
    date: str
    created_at: datetime

@dataclass
class Budget:
    id: int
    user_id: int
    monthly_budget: float
    created_at: datetime

# Common categories
EXPENSE_CATEGORIES = [
    "Food & Dining",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Bills & Utilities",
    "Healthcare",
    "Education",
    "Travel",
    "Other"
]

def format_currency(amount):
    """Format amount as currency"""
    return f"₹{amount:,.2f}"

def validate_date(date_str):
    """Validate date string format YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def get_current_month_year():
    """Get current month and year"""
    now = datetime.now()
    return now.month, now.year

def calculate_budget_status(spent, budget):
    """Calculate budget status"""
    if budget == 0:
        return "No budget set", 0

    percentage = (spent / budget) * 100
    if percentage <= 75:
        status = "Good"
        color = "green"
    elif percentage <= 90:
        status = "Warning"
        color = "orange"
    else:
        status = "Exceeded"
        color = "red"

    return status, percentage