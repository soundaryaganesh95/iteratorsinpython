import os
from io import StringIO
from time import sleep

def filter_log_entries(log_file_path, keywords):
    """
    Generator that reads a log file line by line and yields only the lines 
    containing specified keywords.

    Args:
        log_file_path (str): The path to the log file.
        keywords (list): A list of strings (e.g., ["ERROR", "WARNING"]) to filter for.

    Yields:
        str: A single line from the log file that contains one of the keywords.
    """
    
    print(f"Generator started. Filtering file: '{log_file_path}' for {keywords}")
    
    # --- SIMULATION OF FILE READING START ---
    
    # In a real application, you would open the file using:
    # try:
    #     with open(log_file_path, 'r') as file:
    #         for line in file:
    #             # ... filtering logic below ...
    # except FileNotFoundError:
    #     print(f"Error: Log file not found at {log_file_path}")
    #     return

    # Simulate log file content as a multi-line string/list for demonstration
    simulated_log_content = [
        "2023-10-15 10:00:01 INFO: User 14 logged in successfully.",
        "2023-10-15 10:00:15 WARNING: API response time exceeded 500ms.",
        "2023-10-15 10:00:22 INFO: Data processing routine initiated.",
        "2023-10-15 10:00:30 ERROR: Database connection failed. Retrying...",
        "2023-10-15 10:00:45 DEBUG: Cache cleared.",
        "2023-10-15 10:01:01 WARNING: Low disk space detected on volume C:.",
        "2023-10-15 10:01:10 INFO: Backup complete.",
        "2023-10-15 10:01:15 ERROR: Fatal crash in thread 3. Exiting program.",
        "2023-10-15 10:01:20 INFO: Server heartbeat received.",
        "2023-10-15 10:01:25 DEBUG: Garbage collector run successful."
    ]

    # Use the simulated content for iteration
    file_lines = simulated_log_content
    # --- SIMULATION OF FILE READING END ---
    
    filtered_count = 0
    
    for line in file_lines:
        # Check if the line contains any of the specified keywords
        is_match = False
        for keyword in keywords:
            if keyword in line.upper(): # Check case-insensitively
                is_match = True
                break
        
        if is_match:
            # Yield the matching line
            yield line.strip()
            filtered_count += 1
            
    print(f"\nGenerator finished. Total {filtered_count} matching entries yielded.")

# ----------------------------------------------------------------------
# Main Execution Block: Consumer of the Generator
# ----------------------------------------------------------------------

# 1. Define the log file path and the keywords to filter
LOG_FILE_PATH = "/var/log/application.log"
FILTER_KEYWORDS = ["ERROR", "WARNING"]

print("--- Starting Log File Filtering Demo ---")
print(f"Targeting log levels: {FILTER_KEYWORDS}")

# 2. Create the generator instance
filtered_entries_generator = filter_log_entries(LOG_FILE_PATH, FILTER_KEYWORDS)
count = 1

# 3. Display or process the filtered log entries
for entry in filtered_entries_generator:
    print(f"\n[MATCH {count} FOUND]: {entry}")
    
    # Process the entry here (e.g., send an alert, write to another file, etc.)
    # The key is that processing happens one line at a time, minimizing memory use.
    
    # Small pause for dramatic effect in console output
    sleep(0.1) 
    count += 1
    
print("\n--- Filtering Demo Complete ---")
