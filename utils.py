import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
from models import format_currency, calculate_budget_status
from database import get_monthly_expenses, get_category_expenses, get_budget
from datetime import datetime, timedelta

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def apply_theme(mode='dark'):
    """Apply theme based on mode (dark or light)"""
    if mode == 'dark':
        colors = {
            'primary_bg': '#1a1a2e',
            'secondary_bg': '#16213e',
            'card_bg': '#0f3460',
            'text_primary': '#ecf0f1',
            'text_secondary': '#bdc3c7',
            'accent_primary': '#00d4ff',
            'accent_secondary': '#a855f7',
            'success': '#10b981',
            'error': '#ef4444',
            'warning': '#f59e0b',
            'info': '#3b82f6',
            'border': '#2a2a3e',
            'input_bg': '#0f3460',
            'button_hover': '#00a8cc',
        }
    else:  # light mode
        colors = {
            'primary_bg': '#f8f9fa',
            'secondary_bg': '#ffffff',
            'card_bg': '#f1f3f5',
            'text_primary': '#1f2937',
            'text_secondary': '#6b7280',
            'accent_primary': '#0891b2',
            'accent_secondary': '#7c3aed',
            'success': '#059669',
            'error': '#dc2626',
            'warning': '#d97706',
            'info': '#2563eb',
            'border': '#e5e7eb',
            'input_bg': '#ffffff',
            'button_hover': '#0e7490',
        }
    
    css = f"""
    <style>
    /* Main App */
    .stApp {{
        background-color: {colors['primary_bg']};
        color: {colors['text_primary']};
    }}
    
    /* Sidebar */
    .stSidebar {{
        background-color: {colors['secondary_bg']};
    }}
    
    section[data-testid="stSidebar"] {{
        background-color: {colors['secondary_bg']} !important;
    }}
    
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div {{
        color: {colors['text_primary']} !important;
    }}
    
    /* Text Elements */
    h1, h2, h3, h4, h5, h6 {{
        color: {colors['text_primary']} !important;
    }}
    
    p, label, span {{
        color: {colors['text_primary']} !important;
    }}
    
    /* Form Inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select,
    .stDateInput > div > div > input {{
        background-color: {colors['input_bg']} !important;
        color: {colors['text_primary']} !important;
        border: 2px solid {colors['border']} !important;
        border-radius: 6px !important;
    }}
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus,
    .stDateInput > div > div > input:focus {{
        border: 2px solid {colors['accent_primary']} !important;
    }}
    
    /* Form Labels */
    .stTextInput label,
    .stTextArea label,
    .stNumberInput label,
    .stSelectbox label,
    .stDateInput label {{
        color: {colors['text_primary']} !important;
        font-weight: 600 !important;
    }}
    
    /* Buttons - All Types */
    button,
    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button,
    [data-testid="baseButton-primary"],
    [data-testid="baseButton-secondary"],
    [data-testid="baseButton"] {{
        background-color: {colors['accent_primary']} !important;
        color: white !important;
        border: 2px solid {colors['accent_primary']} !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        padding: 10px 20px !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
    }}
    
    button:hover,
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover,
    [data-testid="baseButton-primary"]:hover,
    [data-testid="baseButton-secondary"]:hover,
    [data-testid="baseButton"]:hover {{
        background-color: {colors['button_hover']} !important;
        border-color: {colors['button_hover']} !important;
        transform: translateY(-2px) !important;
    }}
    
    button:active,
    .stButton > button:active,
    .stFormSubmitButton > button:active,
    .stDownloadButton > button:active,
    [data-testid="baseButton-primary"]:active,
    [data-testid="baseButton-secondary"]:active,
    [data-testid="baseButton"]:active {{
        transform: translateY(0) !important;
    }}
    
    /* Primary buttons */
    .stButton > button[type="primary"],
    [data-testid="baseButton-primary"] {{
        background-color: {colors['accent_primary']} !important;
        color: white !important;
    }}
    
    /* Secondary buttons */
    .stButton > button[type="secondary"],
    [data-testid="baseButton-secondary"] {{
        background-color: {colors['secondary_bg']} !important;
        color: {colors['text_primary']} !important;
        border: 2px solid {colors['accent_primary']} !important;
    }}
    
    .stButton > button[type="secondary"]:hover,
    [data-testid="baseButton-secondary"]:hover {{
        background-color: {colors['border']} !important;
    }}
    
    /* Form submit buttons */
    .stFormSubmitButton > button {{
        background-color: {colors['accent_primary']} !important;
        color: white !important;
    }}
    
    .stFormSubmitButton > button:hover {{
        background-color: {colors['button_hover']} !important;
    }}
    
    /* Download buttons */
    .stDownloadButton > button {{
        background-color: {colors['success']} !important;
        color: white !important;
    }}
    
    .stDownloadButton > button:hover {{
        background-color: {colors['accent_primary']} !important;
    }}
    
    /* Ensure button text is always visible */
    button::before,
    button::after,
    .stButton > button::before,
    .stButton > button::after,
    .stFormSubmitButton > button::before,
    .stFormSubmitButton > button::after {{
        color: white !important;
    }}
    
    /* Date picker calendar buttons */
    [data-testid="stDateInput"] button {{
        background-color: {colors['accent_primary']} !important;
        color: white !important;
    }}
    
    [data-testid="stDateInput"] button:hover {{
        background-color: {colors['button_hover']} !important;
    }}
    
    /* Radio & Checkbox */
    .stRadio > label,
    .stCheckbox > label {{
        color: {colors['text_primary']} !important;
        font-weight: 500 !important;
    }}
    
    /* Selectbox Options */
    select {{
        background-color: {colors['input_bg']} !important;
        color: {colors['text_primary']} !important;
    }}
    
    option {{
        background-color: {colors['secondary_bg']};
        color: {colors['text_primary']};
    }}
    
    /* DataFrames */
    [data-testid="stDataFrame"] {{
        background-color: {colors['card_bg']} !important;
    }}
    
    [data-testid="stDataFrame"] th {{
        background-color: {colors['secondary_bg']} !important;
        color: {colors['text_primary']} !important;
        font-weight: 700 !important;
    }}
    
    [data-testid="stDataFrame"] td {{
        color: {colors['text_primary']} !important;
        background-color: {colors['card_bg']} !important;
    }}
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {{
        background-color: {colors['secondary_bg']};
    }}
    
    .stTabs [data-baseweb="tab"] {{
        color: {colors['text_primary']} !important;
    }}
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {{
        color: {colors['accent_primary']} !important;
    }}
    
    /* Forms */
    .stForm {{
        border: 1px solid {colors['border']};
        border-radius: 8px;
        padding: 1.5rem;
        background-color: {colors['card_bg']};
    }}
    
    /* Expanders */
    .stExpander {{
        border: 1px solid {colors['border']};
        background-color: {colors['card_bg']};
    }}
    
    .stExpander > div > button > span {{
        color: {colors['text_primary']} !important;
    }}
    
    /* Dividers */
    hr {{
        border-color: {colors['border']};
    }}
    
    /* Metrics */
    [data-testid="stMetricContainer"] {{
        background-color: {colors['card_bg']};
        border: 1px solid {colors['border']};
        border-radius: 8px;
        padding: 1rem;
    }}
    
    [data-testid="stMetricContainer"] div {{
        color: {colors['text_primary']} !important;
    }}
    
    /* Alerts */
    [data-testid="stSuccess"] {{
        background-color: rgba(16, 185, 129, 0.15) !important;
        border: 1px solid {colors['success']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stSuccess"] > div {{
        color: {colors['success']} !important;
    }}
    
    [data-testid="stError"] {{
        background-color: rgba(239, 68, 68, 0.15) !important;
        border: 1px solid {colors['error']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stError"] > div {{
        color: {colors['error']} !important;
    }}
    
    [data-testid="stWarning"] {{
        background-color: rgba(245, 158, 11, 0.15) !important;
        border: 1px solid {colors['warning']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stWarning"] > div {{
        color: {colors['warning']} !important;
    }}
    
    [data-testid="stInfo"] {{
        background-color: rgba(59, 130, 246, 0.15) !important;
        border: 1px solid {colors['info']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stInfo"] > div {{
        color: {colors['info']} !important;
    }}
    
    /* Placeholders */
    input::placeholder {{
        color: {colors['text_secondary']} !important;
    }}
    
    textarea::placeholder {{
        color: {colors['text_secondary']} !important;
    }}
    
    /* Links */
    a {{
        color: {colors['accent_primary']} !important;
    }}
    
    a:hover {{
        color: {colors['button_hover']} !important;
    }}
    
    /* Main container */
    .streamlit-container {{
        background-color: {colors['primary_bg']};
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def set_dark_mode():
    """Apply dark mode styling"""
    # Use the new apply_theme function for comprehensive styling
    apply_theme('dark')
    
    # Additional dark mode specific enhancements
    st.markdown(
        """
        <style>
        
        /* DataFrames */
        .stDataFrame {
            background-color: #262730;
        }
        
        [data-testid="stDataFrame"] {
            background-color: #262730 !important;
        }
        
        [data-testid="stDataFrame"] th {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
        }
        
        [data-testid="stDataFrame"] td {
            color: #ffffff !important;
            background-color: #262730 !important;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            background-color: #1e1e1e;
        }
        
        .stTabs [data-baseweb="tab"] {
            color: #ffffff !important;
        }
        
        .stTabs [role="tablist"] button {
            color: #ffffff !important;
        }
        
        /* Forms */
        .stForm {
            border: 1px solid #404854;
            border-radius: 8px;
            padding: 1.5rem;
            background-color: rgba(38, 39, 48, 0.5);
        }
        
        /* Expander */
        .stExpander {
            border: 1px solid #404854;
        }
        
        .stExpander > div > button > span {
            color: #ffffff !important;
        }
        
        /* Divider */
        hr {
            border-color: #404854;
        }
        
        /* Metric containers */
        [data-testid="stMetricContainer"] {
            background-color: rgba(38, 39, 48, 0.3);
            border: 1px solid #404854;
            border-radius: 8px;
            padding: 1rem;
        }
        
        [data-testid="stMetricContainer"] div {
            color: #ffffff !important;
        }
        
        /* Info, warning, error, success messages */
        .stAlert {
            border-radius: 8px;
            padding: 1rem;
        }
        
        [data-testid="stSuccess"] {
            background-color: rgba(39, 174, 96, 0.2) !important;
            border: 2px solid #27ae60 !important;
            color: #2ecc71 !important;
            border-radius: 8px !important;
        }
        
        [data-testid="stSuccess"] > div {
            color: #2ecc71 !important;
        }
        
        [data-testid="stError"] {
            background-color: rgba(231, 76, 60, 0.2) !important;
            border: 2px solid #e74c3c !important;
            color: #ff5757 !important;
            border-radius: 8px !important;
        }
        
        [data-testid="stError"] > div {
            color: #ff5757 !important;
        }
        
        [data-testid="stWarning"] {
            background-color: rgba(241, 196, 15, 0.2) !important;
            border: 2px solid #f39c12 !important;
            color: #ffc300 !important;
            border-radius: 8px !important;
        }
        
        [data-testid="stWarning"] > div {
            color: #ffc300 !important;
        }
        
        [data-testid="stInfo"] {
            background-color: rgba(52, 152, 219, 0.2) !important;
            border: 2px solid #3498db !important;
            color: #5dade2 !important;
            border-radius: 8px !important;
        }
        
        [data-testid="stInfo"] > div {
            color: #5dade2 !important;
        }
        
        /* Column and container styling */
        .streamlit-container {
            background-color: #0e1117;
        }
        
        /* Hide the deploy button and menu icon if needed */
        #MainMenu {
            visibility: hidden;
        }
        
        /* Input placeholder text */
        input::placeholder {
            color: #888888 !important;
        }
        
        textarea::placeholder {
            color: #888888 !important;
        }
        
        /* Select option styling */
        select {
            background-color: #262730 !important;
            color: #ffffff !important;
        }
        
        option {
            background-color: #262730;
            color: #ffffff;
        }
        
        /* Slider styling */
        .stSlider > div > div > div > input {
            accent-color: #ff4b4b;
        }
        
        /* Link styling */
        a {
            color: #3498db !important;
        }
        
        a:hover {
            color: #5dade2 !important;
        }
        
        /* Markdown in sidebar */
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
            color: #ffffff !important;
        }
        
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] label {
            color: #ffffff !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

def set_light_mode():
    """Apply light mode styling"""
    # Use the new apply_theme function for comprehensive styling
    apply_theme('light')

def create_expense_chart(category_data):
    """Create pie chart for category expenses"""
    if not category_data:
        return None

    categories, amounts = zip(*category_data)
    fig = px.pie(
        values=amounts,
        names=categories,
        title="Expenses by Category",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

def create_monthly_chart(user_id, months=6):
    """Create bar chart for monthly expenses"""
    current_date = datetime.now()
    monthly_data = []

    for i in range(months - 1, -1, -1):
        date = current_date - timedelta(days=30 * i)
        month, year = date.month, date.year
        total = get_monthly_expenses(user_id, year, month)
        monthly_data.append((f"{year}-{month:02d}", total))

    if not any(amount for _, amount in monthly_data):
        return None

    months, amounts = zip(*monthly_data)
    fig = px.bar(
        x=months,
        y=amounts,
        title="Monthly Expenses",
        labels={'x': 'Month', 'y': 'Amount (₹)'},
        color=amounts,
        color_continuous_scale='Reds'
    )
    return fig

def export_to_csv(expenses_data):
    """Export expenses data to CSV"""
    df = pd.DataFrame(expenses_data, columns=['ID', 'Amount', 'Category', 'Description', 'Date'])
    csv = df.to_csv(index=False)
    return csv

def show_budget_alert(user_id):
    """Show budget alert if needed"""
    budget = get_budget(user_id)
    if budget == 0:
        return

    current_month, current_year = datetime.now().month, datetime.now().year
    spent = get_monthly_expenses(user_id, current_year, current_month)

    status, percentage = calculate_budget_status(spent, budget)

    if status == "Exceeded":
        st.error(f"🚨 Budget Exceeded! You've spent {format_currency(spent)} out of {format_currency(budget)} ({percentage:.1f}%)")
    elif status == "Warning":
        st.warning(f"⚠️ Budget Warning: {format_currency(spent)} spent out of {format_currency(budget)} ({percentage:.1f}%)")

def format_expenses_for_display(expenses):
    """Format expenses data for display"""
    formatted = []
    for expense in expenses:
        formatted.append({
            'ID': expense[0],
            'Amount': format_currency(expense[1]),
            'Category': expense[2],
            'Description': expense[3] or 'N/A',
            'Date': expense[4]
        })
    return formatted

def validate_expense_input(amount, category, date):
    """Validate expense input"""
    errors = []

    if amount <= 0:
        errors.append("Amount must be greater than 0")

    if not category:
        errors.append("Category is required")

    if not date:
        errors.append("Date is required")

    return errors

def show_success_message(message, auto_hide=True):
    """Display a clean success message"""
    st.success(f"✓ {message}")

def show_error_message(message):
    """Display a clean error message"""
    st.error(f"✗ {message}")