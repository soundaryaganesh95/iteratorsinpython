import os
import time
from typing import Iterator, List, Optional

# --- Global Configuration (Simulates User Role Management) ---
# Change this value to test authorization: try 'admin', 'user', or 'guest'
CURRENT_USER_ROLE = 'admin' 

def get_current_user_role() -> str:
    """Retrieves the current user's simulated role."""
    return CURRENT_USER_ROLE

# --- Decorator 1: Timer ---

def timer_decorator(func):
    """
    A decorator that measures and prints the execution time of the decorated function.
    Useful for performance testing or optimization.
    """
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"\n[Performance Log] Function '{func.__name__}' executed in {elapsed_time:.4f} seconds.")
        return result
    return wrapper

# --- Decorator 2: Role-Based Access Control ---

def role_required(required_role: str):
    """
    A decorator that controls access to the wrapped function based on a user's role.

    If the current user's role does not match the required role, a PermissionError is raised.
    
    :param required_role: The role required to execute the function (e.g., 'admin', 'editor').
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            user_role = get_current_user_role()
            
            if user_role != required_role:
                error_message = (
                    f"Permission Denied: User role '{user_role}' is not authorized to run "
                    f"'{func.__name__}'. Required role: '{required_role}'."
                )
                # Raise an exception for unauthorized access
                raise PermissionError(error_message)
            
            # If authorized, execute the original function
            print(f"[Access Control] Role '{user_role}' is authorized to run '{func.__name__}'.")
            return func(*args, **kwargs)
        return wrapper
    return decorator


# --- Helper Function for Demonstration ---

@timer_decorator # Applying the decorator to time the file creation process
def create_dummy_log_file(filepath: str, num_lines: int = 5000):
    """
    Creates a large dummy log file for testing the generator.
    Includes lines with 'INFO', 'WARNING', and 'ERROR'.
    """
    print(f"Creating dummy log file: {filepath} with {num_lines} lines...")
    log_content = [
        "2023-10-15 10:00:01 INFO: Application started successfully.\n",
        "2023-10-15 10:00:05 WARNING: Deprecated feature X is being used.\n",
        "2023-10-15 10:01:10 ERROR: Failed to connect to database 'prod_db'. Timeout.\n",
        "2023-10-15 10:02:20 INFO: User 'alice' logged in.\n",
        "2023-10-15 10:03:00 ERROR: NullPointerException in module 'auth_service'.\n",
        "2023-10-15 10:04:05 INFO: Processing batch job 123.\n",
        "2023-10-15 10:05:15 WARNING: Low memory available on server Y.\n",
        "2023-10-15 10:06:25 ERROR: Disk full on system C. Write failed.\n",
        "2023-10-15 10:07:30 INFO: System heartbeat successful.\n"
    ]
    with open(filepath, 'w') as f:
        for i in range(num_lines):
            # Rotate through the log_content, adding a line number for uniqueness
            line_template = log_content[i % len(log_content)].strip()
            f.write(f"Line {i+1} | {line_template}\n")
    print("Dummy file creation complete.\n")


# --- Secured Function Example ---

@role_required('admin')
def delete_log_file(filepath: str):
    """Deletes the log file, restricted to 'admin' role."""
    if os.path.exists(filepath):
        os.remove(filepath)
        print(f"File '{filepath}' successfully deleted.")
    else:
        print(f"File '{filepath}' not found, nothing to delete.")


# --- Generator Function (The Core Reader) ---

def log_reader(filepath: str, keywords: Optional[List[str]] = None) -> Iterator[str]:
    """
    A generator function to read a large log file line by line,
    efficiently yielding lines that contain specific keywords.

    1. Reads large log files line by line without loading everything into memory.
    2. Uses 'yield' for efficient processing.
    3. Allows filtering by keywords (case-insensitive).

    :param filepath: The path to the log file.
    :param keywords: A list of strings (keywords) to filter by. If None, all lines are yielded.
    :yield: Each matching line from the log file (including newline character).
    """
    try:
        # Open the file safely. The 'with' statement ensures the file is closed.
        with open(filepath, 'r') as logfile:
            # Prepare keywords for case-insensitive filtering
            filter_keywords = [k.lower() for k in keywords] if keywords else None

            # Iterate line by line. This prevents reading the whole file at once.
            for line in logfile:
                if filter_keywords:
                    # Check if the line contains any of the required keywords
                    line_lower = line.lower()
                    
                    # If any keyword is found in the line, yield it
                    if any(k in line_lower for k in filter_keywords):
                        yield line
                else:
                    # If no keywords are provided, yield all lines
                    yield line

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")


# --- Demonstration Helpers ---

@timer_decorator # Apply the decorator to time the entire filtering and counting process
def count_filtered_lines(filepath: str, keywords: List[str]) -> int:
    """Helper function to run through the log_reader generator and count matching lines."""
    count = 0
    # Consuming the generator forces the file reading and filtering to execute
    for _ in log_reader(filepath, keywords=keywords):
        count += 1
    return count


# --- Demonstration ---

if __name__ == "__main__":
    LOG_FILE = "application.log"
    
    # Ensure the dummy file exists for the demonstration
    if not os.path.exists(LOG_FILE):
        create_dummy_log_file(LOG_FILE)
    else:
        print(f"Using existing log file: {LOG_FILE}\n")

    # Example 1: Filtering only for 'ERROR'
    print("--- Example 1: Filtering for 'ERROR' (First 5 matches) ---")
    error_count = 0
    error_reader = log_reader(LOG_FILE, keywords=["ERROR"])
    
    for line in error_reader:
        if error_count < 5:
            print(f"MATCH: {line.strip()}") 
        error_count += 1
    
    print(f"\nTotal 'ERROR' lines found: {error_count}")

    print("\n" + "="*70 + "\n")

    # Example 2: Filtering for multiple keywords ('WARNING' and 'Database')
    print("--- Example 2: Filtering for 'WARNING' or 'Database' (First 5 matches) ---")
    multi_count = 0
    multi_reader = log_reader(LOG_FILE, keywords=["warning", "Database"])
    
    for line in multi_reader:
        if multi_count < 5:
            print(f"MATCH: {line.strip()}")
        multi_count += 1

    print(f"\nTotal 'WARNING' or 'Database' lines found: {multi_count}")

    print("\n" + "="*70 + "\n")

    # Example 3: Using the Timer Decorator
    print("--- Example 3: Timer Decorator Usage ---")
    total_found = count_filtered_lines(LOG_FILE, ["INFO"])
    print(f"Total 'INFO' lines counted by decorated function: {total_found}")
    print("Note: The execution time for the counting function is logged above by the decorator.")

    print("\n" + "="*70 + "\n")

    # Example 4: Using the Role-Based Access Control Decorator
    print(f"--- Example 4: Role-Required Decorator (Current Role: '{CURRENT_USER_ROLE}') ---")
    
    # Set the role to 'admin' (default) to see successful execution
    # Try changing CURRENT_USER_ROLE at the top of the file to 'user' to see the PermissionError
    try:
        delete_log_file(LOG_FILE)
    except PermissionError as e:
        print(f"ACCESS FAILED: {e}")
    finally:
        # Recreate the file if it was deleted for subsequent runs
        if not os.path.exists(LOG_FILE):
             # Temporarily bypass the role check on the creation function if needed, 
             # but since it's only decorated with @timer_decorator, it will run fine.
            create_dummy_log_file(LOG_FILE, num_lines=10) # Smaller file for fast recreation
