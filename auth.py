from database import create_user, authenticate_user, get_user_by_id

def login_user(username, password):
    """Login user and return user_id if successful"""
    user_id = authenticate_user(username, password)
    return user_id

def register_user(username, password, email=None):
    """Register a new user"""
    user_id = create_user(username, password, email)
    return user_id is not None

def get_current_user(user_id):
    """Get current user information"""
    return get_user_by_id(user_id)