import os
from typing import Iterator, List, Optional

# --- Helper Function for Demonstration ---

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
    # The generator only processes the file as lines are requested by the 'for' loop.
    error_reader = log_reader(LOG_FILE, keywords=["ERROR"])
    
    for line in error_reader:
        if error_count < 5:
            # .strip() removes the trailing newline character for clean printing
            print(f"MATCH: {line.strip()}") 
        error_count += 1
    
    print(f"\nTotal 'ERROR' lines found: {error_count}")

    print("\n" + "="*70 + "\n")

    # Example 2: Filtering for multiple keywords ('WARNING' and 'Database')
    print("--- Example 2: Filtering for 'WARNING' or 'Database' (First 5 matches) ---")
    multi_count = 0
    # Demonstrating a mix of case and multiple keywords.
    multi_reader = log_reader(LOG_FILE, keywords=["warning", "Database"])
    
    for line in multi_reader:
        if multi_count < 5:
            print(f"MATCH: {line.strip()}")
        multi_count += 1

    print(f"\nTotal 'WARNING' or 'Database' lines found: {multi_count}")

    # Note: To see the true memory benefit, you'd run this on a file 1GB or larger.
