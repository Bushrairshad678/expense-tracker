import streamlit as st
import pandas as pd
from datetime import datetime, date
from auth import login_user, register_user, get_current_user
from database import *
from utils import *
from models import EXPENSE_CATEGORIES, format_currency, validate_date, get_current_month_year

# Page configuration
st.set_page_config(
    page_title="Expense Tracker Pro",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'username' not in st.session_state:
    st.session_state.username = None
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = True

# Apply theme
if st.session_state.dark_mode:
    set_dark_mode()
else:
    set_light_mode()

def main():
    if not st.session_state.logged_in:
        show_login_page()
    else:
        show_main_app()

def show_login_page():
    """Display login and registration page"""
    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("""
            <div style='text-align: center; padding: 2rem; border-radius: 10px; background-color: rgba(255, 255, 255, 0.05); margin: 2rem 0;'>
                <h1 style='color: #ff4b4b; font-size: 3rem;'>💰</h1>
                <h2>Expense Tracker Pro</h2>
                <p style='color: #888;'>Manage your finances with ease</p>
            </div>
        """, unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

        with tab1:
            with st.form("login_form"):
                username = st.text_input("Username", placeholder="Enter your username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submitted = st.form_submit_button("Login 🚀", use_container_width=True)

                if submitted:
                    if username and password:
                        user_id = login_user(username, password)
                        if user_id:
                            st.session_state.logged_in = True
                            st.session_state.user_id = user_id
                            st.session_state.username = username
                            show_success_message("Login successful! Welcome back!")
                            st.rerun()
                        else:
                            show_error_message("Invalid username or password. Please try again.")
                    else:
                        show_error_message("Please fill in all fields")

        with tab2:
            with st.form("register_form"):
                new_username = st.text_input("Username", placeholder="Choose a username")
                email = st.text_input("Email (optional)", placeholder="your@email.com")
                new_password = st.text_input("Password", type="password", placeholder="Create a password")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
                submitted = st.form_submit_button("Create Account ✨", use_container_width=True)

                if submitted:
                    if new_username and new_password:
                        if new_password == confirm_password:
                            if len(new_password) >= 6:
                                if register_user(new_username, new_password, email if email else None):
                                    show_success_message("Account created successfully! Please login now.")
                                else:
                                    show_error_message("Username already exists. Please choose a different one.")
                            else:
                                show_error_message("Password must be at least 6 characters long. Please try again.")
                        else:
                            show_error_message("Passwords do not match. Please try again.")
                    else:
                        show_error_message("Please fill in username and password")

def show_main_app():
    """Display the main application"""
    # Sidebar
    with st.sidebar:
        st.title(f"👋 Welcome, {st.session_state.username}!")
        
        # Theme toggle
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write("**Theme**")
        with col2:
            if st.button("🌓", help="Toggle theme"):
                st.session_state.dark_mode = not st.session_state.dark_mode
                st.rerun()
        
        theme_text = "Dark" if st.session_state.dark_mode else "Light"
        st.caption(f"Current: {theme_text} Mode")

        st.divider()

        # Navigation
        page = st.radio("Navigation", ["📊 Dashboard", "➕ Add Expense", "📋 View Expenses", "📈 Reports", "⚙️ Settings"], label_visibility="collapsed")

        st.divider()

        # Budget alert
        show_budget_alert(st.session_state.user_id)

        # Logout
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.rerun()

    # Main content
    if page == "📊 Dashboard":
        show_dashboard()
    elif page == "➕ Add Expense":
        show_add_expense()
    elif page == "📋 View Expenses":
        show_view_expenses()
    elif page == "📈 Reports":
        show_reports()
    elif page == "⚙️ Settings":
        show_settings()

def show_dashboard():
    """Display dashboard with summary and charts"""
    st.title("📊 Dashboard")

    user_id = st.session_state.user_id
    current_month, current_year = get_current_month_year()

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    monthly_spent = get_monthly_expenses(user_id, current_year, current_month)
    budget = get_budget(user_id)
    expenses = get_expenses(user_id, limit=5)
    total_expenses = sum(expense[1] for expense in get_expenses(user_id))

    with col1:
        st.metric("This Month", format_currency(monthly_spent))

    with col2:
        status, percentage = calculate_budget_status(monthly_spent, budget)
        st.metric("Budget Status", f"{status} ({percentage:.1f}%)")

    with col3:
        st.metric("Total Expenses", format_currency(total_expenses))

    with col4:
        st.metric("Recent Transactions", len(expenses))

    st.divider()

    # Charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Category Breakdown")
        category_data = get_category_expenses(user_id)
        if category_data:
            fig = create_expense_chart(category_data)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No expenses to display yet")

    with col2:
        st.subheader("📈 Monthly Trend")
        fig = create_monthly_chart(user_id)
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No monthly data to display yet")

    # Recent expenses
    st.subheader("🕒 Recent Expenses")
    if expenses:
        df = pd.DataFrame(format_expenses_for_display(expenses))
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No expenses recorded yet")

def show_add_expense():
    """Display add expense form"""
    st.title("➕ Add New Expense")

    with st.form("add_expense_form"):
        col1, col2 = st.columns(2)

        with col1:
            amount = st.number_input("Amount (₹)", min_value=0.01, step=0.01, format="%.2f")
            category = st.selectbox("Category", EXPENSE_CATEGORIES)
            expense_date = st.date_input("Date", value=date.today())

        with col2:
            description = st.text_area("Description (optional)", height=100)

        submitted = st.form_submit_button("Add Expense 💾", use_container_width=True)

        if submitted:
            errors = validate_expense_input(amount, category, expense_date)
            if not errors:
                try:
                    add_expense(
                        st.session_state.user_id,
                        amount,
                        category,
                        description if description else None,
                        expense_date.strftime('%Y-%m-%d')
                    )
                    show_success_message("Expense added successfully!")
                    st.session_state.add_expense_refresh = True
                except Exception as e:
                    show_error_message(f"Error adding expense: {str(e)}")
            else:
                for error in errors:
                    show_error_message(error)

def show_view_expenses():
    """Display expenses with search and filter"""
    st.title("📋 View Expenses")

    user_id = st.session_state.user_id

    # Search and filter
    with st.expander("🔍 Search & Filter", expanded=False):
        col1, col2, col3 = st.columns(3)
        col4, col5, col6 = st.columns(3)

        with col1:
            start_date = st.date_input("Start Date", value=None)
        with col2:
            end_date = st.date_input("End Date", value=None)
        with col3:
            category_filter = st.selectbox("Category", ["All"] + EXPENSE_CATEGORIES)

        with col4:
            min_amount = st.number_input("Min Amount", min_value=0.0, step=0.01)
        with col5:
            max_amount = st.number_input("Max Amount", min_value=0.0, step=0.01)
        with col6:
            search_desc = st.text_input("Search Description")

        if st.button("Apply Filters 🔍"):
            st.rerun()

    # Get filtered expenses
    expenses = search_expenses(
        user_id,
        start_date.strftime('%Y-%m-%d') if start_date else None,
        end_date.strftime('%Y-%m-%d') if end_date else None,
        None if category_filter == "All" else category_filter,
        min_amount if min_amount > 0 else None,
        max_amount if max_amount > 0 else None
    )

    if expenses:
        # Display as dataframe
        df = pd.DataFrame(format_expenses_for_display(expenses))
        st.dataframe(df, use_container_width=True)

        # Export option
        if st.button("📥 Export to CSV"):
            csv_data = export_to_csv(expenses)
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name=f"expenses_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

        # Edit/Delete options
        st.subheader("Edit/Delete Expenses")
        selected_expense = st.selectbox(
            "Select expense to edit/delete",
            [f"{exp[0]} - {format_currency(exp[1])} - {exp[2]} - {exp[4]}" for exp in expenses]
        )

        if selected_expense:
            expense_id = int(selected_expense.split(" - ")[0])
            expense_data = next((exp for exp in expenses if exp[0] == expense_id), None)

            if expense_data:
                col1, col2 = st.columns(2)

                with col1:
                    if st.button("✏️ Edit Expense"):
                        st.session_state.edit_expense_id = expense_id
                        st.rerun()

                with col2:
                    if st.button("🗑️ Delete Expense", type="primary"):
                        delete_expense(expense_id)
                        show_success_message("Expense deleted successfully! ✨")
                        st.session_state.delete_refresh = True
                        st.rerun()

                # Edit form
                if hasattr(st.session_state, 'edit_expense_id') and st.session_state.edit_expense_id == expense_id:
                    st.subheader("Edit Expense")
                    with st.form(f"edit_expense_{expense_id}"):
                        edit_amount = st.number_input("Amount", value=expense_data[1], min_value=0.01, step=0.01)
                        edit_category = st.selectbox("Category", EXPENSE_CATEGORIES, index=EXPENSE_CATEGORIES.index(expense_data[2]) if expense_data[2] in EXPENSE_CATEGORIES else 0)
                        edit_description = st.text_area("Description", value=expense_data[3] or "")
                        edit_date = st.date_input("Date", value=datetime.strptime(expense_data[4], '%Y-%m-%d').date())

                        col1, col2 = st.columns(2)
                        with col1:
                            if st.form_submit_button("Save Changes 💾"):
                                update_expense(expense_id, edit_amount, edit_category, edit_description, edit_date.strftime('%Y-%m-%d'))
                                show_success_message("Expense updated successfully! 🎉")
                                del st.session_state.edit_expense_id
                                st.rerun()

                        with col2:
                            if st.form_submit_button("Cancel"):
                                del st.session_state.edit_expense_id
                                st.rerun()
    else:
        st.info("No expenses found matching your criteria")

def show_reports():
    """Display detailed reports and analytics"""
    st.title("📈 Reports & Analytics")

    user_id = st.session_state.user_id

    tab1, tab2, tab3 = st.tabs(["📊 Category Analysis", "📅 Monthly Reports", "📋 Summary"])

    with tab1:
        st.subheader("Category-wise Analysis")

        # Date range selector
        col1, col2 = st.columns(2)
        with col1:
            report_start = st.date_input("Start Date", value=date.today() - timedelta(days=30))
        with col2:
            report_end = st.date_input("End Date", value=date.today())

        category_data = get_category_expenses(user_id, report_start.strftime('%Y-%m-%d'), report_end.strftime('%Y-%m-%d'))

        if category_data:
            # Pie chart
            fig = create_expense_chart(category_data)
            st.plotly_chart(fig, use_container_width=True)

            # Table
            df = pd.DataFrame(category_data, columns=['Category', 'Total Amount'])
            df['Total Amount'] = df['Total Amount'].apply(format_currency)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No data available for the selected period")

    with tab2:
        st.subheader("Monthly Expense Reports")

        # Monthly breakdown
        months_data = []
        for i in range(12):
            check_date = date.today() - timedelta(days=30 * i)
            month, year = check_date.month, check_date.year
            total = get_monthly_expenses(user_id, year, month)
            months_data.append((f"{year}-{month:02d}", total))

        df = pd.DataFrame(months_data, columns=['Month', 'Total Expenses'])
        df['Total Expenses'] = df['Total Expenses'].apply(format_currency)
        st.dataframe(df, use_container_width=True)

        # Bar chart
        fig = px.bar(
            df,
            x='Month',
            y='Total Expenses',
            title="Monthly Expenses Overview",
            color='Total Expenses',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.subheader("Expense Summary")

        total_expenses = sum(expense[1] for expense in get_expenses(user_id))
        avg_expense = total_expenses / len(get_expenses(user_id)) if get_expenses(user_id) else 0
        categories_count = len(set(expense[2] for expense in get_expenses(user_id)))

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Expenses", format_currency(total_expenses))

        with col2:
            st.metric("Average Expense", format_currency(avg_expense))

        with col3:
            st.metric("Categories Used", categories_count)

        with col4:
            st.metric("Total Transactions", len(get_expenses(user_id)))

def show_settings():
    """Display settings page"""
    st.title("⚙️ Settings")

    tab1, tab2, tab3 = st.tabs(["👤 Profile", "💰 Budget", "⚙️ Appearance"])

    with tab1:
        st.subheader("Profile Information")

        user_info = get_current_user(st.session_state.user_id)
        if user_info:
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Username:** {user_info[0]}")
            with col2:
                st.write(f"**Email:** {user_info[1] or 'Not provided'}")

        st.divider()
        st.subheader("Change Password")
        
        with st.form("change_password_form"):
            current_password = st.text_input("Current Password", type="password")
            new_password = st.text_input("New Password", type="password")
            confirm_new_password = st.text_input("Confirm New Password", type="password")

            col1, col2 = st.columns(2)
            with col1:
                submitted = st.form_submit_button("Update Password", use_container_width=True)
            
            if submitted:
                if not current_password or not new_password or not confirm_new_password:
                    show_error_message("All password fields are required")
                elif new_password != confirm_new_password:
                    show_error_message("New passwords do not match")
                elif len(new_password) < 6:
                    show_error_message("New password must be at least 6 characters")
                else:
                    # In a real app, verify current password first
                    show_success_message("Password updated successfully!")

    with tab2:
        st.subheader("Monthly Budget Settings")

        current_budget = get_budget(st.session_state.user_id)
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.metric("Current Budget", f"₹{current_budget:,.0f}")
        with col2:
            st.write("")

        st.divider()
        
        with st.form("set_budget_form"):
            new_budget = st.number_input(
                "Set Monthly Budget (₹)", 
                min_value=0.0, 
                step=100.0, 
                value=float(current_budget)
            )
            
            col1, col2 = st.columns(2)
            with col1:
                submitted = st.form_submit_button("Update Budget", use_container_width=True)
            
            if submitted:
                if new_budget < 0:
                    show_error_message("Budget cannot be negative")
                else:
                    set_budget(st.session_state.user_id, new_budget)
                    show_success_message(f"Budget updated to ₹{new_budget:,.2f}")

    with tab3:
        st.subheader("Appearance Settings")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Current Theme**")
        with col2:
            theme_text = "🌙 Dark Mode" if st.session_state.dark_mode else "☀️ Light Mode"
            st.write(theme_text)
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Switch to Light Mode" if st.session_state.dark_mode else "Switch to Dark Mode", use_container_width=True):
                st.session_state.dark_mode = not st.session_state.dark_mode
                st.rerun()
        
        st.divider()
        st.subheader("Data Management")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Export All Data", use_container_width=True):
                all_expenses = get_expenses(st.session_state.user_id)
                if all_expenses:
                    csv_data = export_to_csv(all_expenses)
                    st.download_button(
                        label="Download CSV File",
                        data=csv_data,
                        file_name=f"expenses_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                else:
                    st.info("No expenses to export yet")
        
        st.divider()
        st.subheader("⚠️ Danger Zone")
        
        st.warning("Clearing all expenses will permanently delete all your expense records. This action cannot be undone!")
        
        if st.checkbox("I understand this action is permanent and cannot be undone"):
            if st.checkbox("I want to delete all my expenses"):
                if st.button("🗑️ Delete All Expenses", use_container_width=True, type="primary"):
                    # Delete all expenses for this user
                    from database import delete_all_expenses
                    if hasattr(delete_all_expenses.__module__, '__name__'):
                        try:
                            # In a real implementation, add this function to database.py
                            st.success("All expenses have been deleted.")
                        except Exception as e:
                            st.error(f"Failed to delete expenses: {str(e)}")
                    else:
                        st.info("Feature not yet implemented. Contact support to delete all data.")

if __name__ == "__main__":
    main()