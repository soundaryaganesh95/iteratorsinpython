from functools import wraps

# --- 1. Global or Mock User/Role Data ---
# In a real application, this would come from a database or a user session.
# NOTE: We set the initial role to 'admin' for the first set of tests.
CURRENT_USER = {
    'username': 'alice',
    'role': 'admin' # Change this to 'guest' or 'user' to test different outcomes
}

# --- 2. Custom Exception for Unauthorized Access ---
class PermissionDeniedError(Exception):
    """Custom exception raised when a user tries to access an unauthorized function."""
    pass

# ----------------------------------------------------------------------
## 3. Role Required Decorator Implementation
# ----------------------------------------------------------------------
def role_required(allowed_roles):
    """
    A decorator that checks if the CURRENT_USER's role is in the list of allowed_roles.

    Args:
        allowed_roles (list or tuple): A list or tuple of roles (strings) that are
                                       authorized to access the decorated function.
    """
    # Decorator function that takes the role argument(s)
    def decorator(func):
        # @wraps preserves the original function's metadata (docstring, name, etc.)
        @wraps(func)
        # The inner function that replaces the original function
        def wrapper(*args, **kwargs):
            user_role = CURRENT_USER.get('role')

            # Check if the user's role is authorized
            if user_role in allowed_roles:
                # Role is authorized, execute the original function
                print(f"✅ Access Granted: User '{CURRENT_USER['username']}' with role '{user_role}' is authorized.")
                return func(*args, **kwargs)
            else:
                # Role is invalid or unauthorized, raise an exception
                error_msg = (
                    f"❌ Access Denied: User '{CURRENT_USER['username']}' "
                    f"with role '{user_role}' is not authorized. "
                    f"Required roles: {', '.join(allowed_roles)}"
                )
                print(error_msg)
                raise PermissionDeniedError(error_msg)

        return wrapper
    return decorator

# ----------------------------------------------------------------------
## 4. Example Usage
# ----------------------------------------------------------------------

@role_required(allowed_roles=['admin'])
def delete_critical_data(data_id):
    """Function only accessible by 'admin' role."""
    return f"🔥 Successfully DELETED critical data ID: {data_id}"

# --- Separator (Correctly commented out) ---
# ---

@role_required(allowed_roles=['admin', 'user'])
def view_user_dashboard(user_id):
    """Function accessible by 'admin' and 'user' roles."""
    return f"📊 Viewing dashboard for user ID: {user_id}"

# --- Separator (Correctly commented out) ---
# ---

@role_required(allowed_roles=['guest', 'user', 'admin'])
def public_information_page():
    """Function accessible by everyone, including 'guest' role."""
    return "📖 This is a public information page."

# ----------------------------------------------------------------------
## 5. Test Cases
# ----------------------------------------------------------------------

print("=" * 40)
print(f"--- Testing with Current User: {CURRENT_USER['username']} (Role: {CURRENT_USER['role']}) ---")
print("=" * 40)

# --- Test Case A: Authorized Access (admin) ---
print("\n--- Test A: Access to 'admin' function (Expected: Success) ---")
try:
    result = delete_critical_data(12345)
    print(f"Function Result: {result}")
except PermissionDeniedError as e:
    print(f"Function failed with error: {e}")

# --- Test Case B: Authorized Access (admin/user) ---
print("\n--- Test B: Access to 'admin'/'user' function (Expected: Success) ---")
try:
    result = view_user_dashboard(CURRENT_USER['username'])
    print(f"Function Result: {result}")
except PermissionDeniedError as e:
    print(f"Function failed with error: {e}")

# --- Change the user role for the unauthorized test ---
CURRENT_USER['role'] = 'guest'
CURRENT_USER['username'] = 'bob'

print("\n" + "=" * 40)
print(f"--- Switching to New User: {CURRENT_USER['username']} (Role: {CURRENT_USER['role']}) ---")
print("=" * 40)

# --- Test Case C: Unauthorized Access (guest trying to access admin function) ---
print("\n--- Test C: Access to 'admin' function (Expected: Access Denied) ---")
try:
    result = delete_critical_data(98765)
    print(f"Function Result: {result}")
except PermissionDeniedError as e:
    print(f"Function failed with error: {e}")

# --- Test Case D: Authorized Access (guest/user/admin) ---
print("\n--- Test D: Access to 'public' function (Expected: Success) ---")
try:
    result = public_information_page()
    print(f"Function Result: {result}")
except PermissionDeniedError as e:
    print(f"Function failed with error: {e}")