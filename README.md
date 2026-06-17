# Expense Tracker Pro 💰

A comprehensive, professional expense tracking application built with Python and Streamlit.

## Features

### ✅ Core Features
- **Secure Authentication**: User registration and login with password hashing
- **Add Expenses**: Record expenses with amount, category, date, and description
- **View & Manage Expenses**: Complete CRUD operations (Create, Read, Update, Delete)
- **Advanced Search & Filter**: Filter by date range, category, and amount
- **Data Export**: Export expenses to CSV format

### 📊 Analytics & Reports
- **Interactive Charts**: Pie charts for category breakdown, bar charts for monthly trends
- **Monthly Summaries**: Track spending patterns over time
- **Category Analysis**: Detailed breakdown of spending by category
- **Budget Management**: Set monthly budgets with alerts when exceeded

### 🎨 User Experience
- **Modern UI**: Clean, responsive interface with dark/light mode toggle
- **Real-time Updates**: Live budget alerts and spending notifications
- **Mobile Friendly**: Responsive design that works on all devices
- **Intuitive Navigation**: Easy-to-use sidebar navigation

## Project Structure

```
expense-tracker/
├── app.py              # Main Streamlit application
├── database.py         # Database operations and schema
├── auth.py             # Authentication functions
├── models.py           # Data models and utilities
├── utils.py            # UI helpers and chart functions
├── requirements.txt    # Python dependencies
└── expense_tracker.db  # SQLite database (created automatically)
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone/Download the Project
```bash
cd "C:\Users\User\Desktop\ExpenseTracker 3 latest"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Required packages:**
- streamlit: Web framework for the UI
- pandas: Data manipulation and analysis
- matplotlib: Chart generation
- bcrypt: Password hashing
- plotly: Interactive charts
- openpyxl: Excel file support

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage Guide

### 1. Registration & Login
- **Register**: Create a new account with username and password
- **Login**: Use your credentials to access the application
- Passwords are securely hashed and stored

### 2. Dashboard
- View key metrics: monthly spending, budget status, total expenses
- Interactive charts showing spending patterns
- Recent transactions overview

### 3. Adding Expenses
- Enter amount, select category, choose date, add description
- Categories include: Food, Transportation, Shopping, Bills, etc.
- All fields are validated before saving

### 4. Managing Expenses
- **View**: Browse all expenses in a table format
- **Search & Filter**: Find expenses by date, category, or amount range
- **Edit**: Modify existing expense details
- **Delete**: Remove unwanted expenses
- **Export**: Download expense data as CSV

### 5. Reports & Analytics
- **Category Analysis**: Pie chart showing spending distribution
- **Monthly Reports**: Bar chart of monthly spending trends
- **Summary Statistics**: Total expenses, averages, category counts

### 6. Budget Management
- Set monthly budget limits
- Receive alerts when approaching or exceeding budget
- Visual indicators for budget status

### 7. Settings
- **Profile**: View account information
- **Budget**: Set and modify monthly budget
- **Preferences**: Export data, change password
- **Theme**: Toggle between dark and light modes

## Database Schema

The application uses SQLite with the following tables:

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Expenses Table
```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

### Budgets Table
```sql
CREATE TABLE budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    monthly_budget REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

## Security Features

- **Password Hashing**: Uses bcrypt for secure password storage
- **Session Management**: Proper user session handling
- **Input Validation**: All user inputs are validated
- **SQL Injection Protection**: Parameterized queries used throughout

## Technical Details

- **Framework**: Streamlit for web interface
- **Database**: SQLite for data persistence
- **Charts**: Plotly for interactive visualizations
- **Styling**: Custom CSS for modern UI
- **Architecture**: Modular design with separate concerns

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure all packages are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Port Already in Use**: Change the port if 8501 is occupied
   ```bash
   streamlit run app.py --server.port 8502
   ```

3. **Database Errors**: The database is created automatically on first run

4. **Chart Not Displaying**: Ensure matplotlib and plotly are installed correctly

### Getting Help

If you encounter issues:
1. Check the terminal output for error messages
2. Verify all dependencies are installed
3. Ensure Python 3.8+ is being used
4. Check file permissions for database creation

## Future Enhancements

- Email notifications for budget alerts
- Recurring expense templates
- Multi-currency support
- Advanced reporting with PDF export
- Mobile app version
- Cloud backup integration

## License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Python, Streamlit, and modern web technologies**