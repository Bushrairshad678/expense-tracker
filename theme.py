"""
Theme Configuration for Expense Tracker
Modern color palette with dark and light modes
"""

# Color Palette
COLORS = {
    # Dark Mode
    'dark': {
        'primary_bg': '#1a1a2e',           # Dark blue background
        'secondary_bg': '#16213e',          # Darker blue
        'card_bg': '#0f3460',               # Navy blue cards
        'text_primary': '#ecf0f1',          # Light text
        'text_secondary': '#bdc3c7',        # Muted text
        'accent_primary': '#00d4ff',        # Cyan accent
        'accent_secondary': '#a855f7',      # Purple accent
        'success': '#10b981',               # Green
        'error': '#ef4444',                 # Red
        'warning': '#f59e0b',               # Amber
        'info': '#3b82f6',                  # Blue
        'border': '#2a2a3e',                # Subtle border
        'input_bg': '#0f3460',              # Input background
        'button_hover': '#00a8cc',          # Cyan hover
    },
    # Light Mode
    'light': {
        'primary_bg': '#f8f9fa',            # Light gray background
        'secondary_bg': '#ffffff',          # White
        'card_bg': '#f1f3f5',               # Light gray cards
        'text_primary': '#1f2937',          # Dark text
        'text_secondary': '#6b7280',        # Muted text
        'accent_primary': '#0891b2',        # Dark cyan
        'accent_secondary': '#7c3aed',      # Dark purple
        'success': '#059669',               # Green
        'error': '#dc2626',                 # Red
        'warning': '#d97706',               # Amber
        'info': '#2563eb',                  # Blue
        'border': '#e5e7eb',                # Light border
        'input_bg': '#ffffff',              # Input background
        'button_hover': '#0e7490',          # Dark cyan hover
    }
}

def get_theme_css(mode='dark'):
    """Generate CSS for the selected theme mode"""
    colors = COLORS[mode]
    
    return f"""
    <style>
    :root {{
        --primary-bg: {colors['primary_bg']};
        --secondary-bg: {colors['secondary_bg']};
        --card-bg: {colors['card_bg']};
        --text-primary: {colors['text_primary']};
        --text-secondary: {colors['text_secondary']};
        --accent-primary: {colors['accent_primary']};
        --accent-secondary: {colors['accent_secondary']};
        --success: {colors['success']};
        --error: {colors['error']};
        --warning: {colors['warning']};
        --info: {colors['info']};
        --border: {colors['border']};
        --input-bg: {colors['input_bg']};
        --button-hover: {colors['button_hover']};
    }}
    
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
        box-shadow: 0 0 0 3px rgba({self._hex_to_rgb(colors['accent_primary'])}, 0.1) !important;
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
    
    /* Buttons */
    .stButton > button {{
        background-color: {colors['accent_primary']} !important;
        color: white !important;
        border: none !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }}
    
    .stButton > button:hover {{
        background-color: {colors['button_hover']} !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba({self._hex_to_rgb(colors['accent_primary'])}, 0.3) !important;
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
        border-bottom: 2px solid {colors['border']} !important;
    }}
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {{
        border-bottom: 2px solid {colors['accent_primary']} !important;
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
    
    /* Alerts - Success */
    [data-testid="stSuccess"] {{
        background-color: rgba(16, 185, 129, 0.15) !important;
        border: 1px solid {colors['success']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stSuccess"] > div {{
        color: {colors['success']} !important;
    }}
    
    /* Alerts - Error */
    [data-testid="stError"] {{
        background-color: rgba(239, 68, 68, 0.15) !important;
        border: 1px solid {colors['error']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stError"] > div {{
        color: {colors['error']} !important;
    }}
    
    /* Alerts - Warning */
    [data-testid="stWarning"] {{
        background-color: rgba(245, 158, 11, 0.15) !important;
        border: 1px solid {colors['warning']} !important;
        border-radius: 6px !important;
        padding: 12px 16px !important;
    }}
    
    [data-testid="stWarning"] > div {{
        color: {colors['warning']} !important;
    }}
    
    /* Alerts - Info */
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
    
    /* Column */
    .streamlit-container {{
        background-color: {colors['primary_bg']};
    }}
    
    /* Custom message styling */
    .success-box {{
        background-color: rgba(16, 185, 129, 0.15);
        border: 1px solid {colors['success']};
        border-radius: 6px;
        padding: 12px 16px;
        color: {colors['success']};
        margin: 8px 0;
        font-weight: 500;
    }}
    
    .error-box {{
        background-color: rgba(239, 68, 68, 0.15);
        border: 1px solid {colors['error']};
        border-radius: 6px;
        padding: 12px 16px;
        color: {colors['error']};
        margin: 8px 0;
        font-weight: 500;
    }}
    </style>
    """

@staticmethod
def _hex_to_rgb(hex_color):
    """Convert hex color to RGB string for CSS"""
    hex_color = hex_color.lstrip('#')
    return f"{int(hex_color[0:2], 16)}, {int(hex_color[2:4], 16)}, {int(hex_color[4:6], 16)}"
