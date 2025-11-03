import csv
import os
import random

# --- Configuration ---
CSV_FILE_NAME = "large_data_mock.csv"
TOTAL_RECORDS = 100_000 # Simulating a large file

# ----------------------------------------------------------------------
# Helper Function: Create Mock CSV File
# ----------------------------------------------------------------------
def create_mock_csv(filepath, num_records):
    """Creates a mock CSV file for testing purposes."""
    if os.path.exists(filepath):
        print(f"File '{filepath}' already exists. Skipping creation.")
        return

    print(f"Creating mock CSV file with {num_records:,} records...")
    
    departments = ['Engineering', 'Marketing', 'Sales', 'HR', 'Finance']
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Write Header
        writer.writerow(['Employee_ID', 'Name', 'Department', 'Salary'])
        
        # Write Data Records
        for i in range(1, num_records + 1):
            employee_id = f"EMP{i:05d}"
            name = f"User_{i}"
            department = random.choice(departments)
            # Generate salaries, making some high and some low for filtering
            salary = random.choice(range(30000, 150000, 10000))
            writer.writerow([employee_id, name, department, salary])
            
    print("Mock CSV creation complete.")


# ----------------------------------------------------------------------
# 1. CSV Reader Generator Function
# ----------------------------------------------------------------------
def csv_reader(filepath, filter_condition=None):
    """
    A generator function that reads a CSV file line by line without 
    loading the entire file into memory.

    Args:
        filepath (str): The path to the CSV file.
        filter_condition (callable, optional): A function that takes (header, row) 
            and returns True if the row should be yielded, False otherwise.
    
    Yields:
        list: The next row of data (as a list of strings).
    """
    try:
        # Open the file in read mode ('r') with 'newline=' to handle cross-platform line endings
        with open(filepath, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            
            # 1. Read the header row (only reading one line)
            try:
                header = next(reader)
            except StopIteration:
                # File is empty
                return 

            # 2. Iterate over remaining data rows
            for row in reader:
                # 3. Apply filter condition if provided
                if filter_condition is None or filter_condition(header, row):
                    # 4. Use yield to return the row one at a time
                    yield row

    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
    except Exception as e:
        print(f"An error occurred during file reading: {e}")

# ----------------------------------------------------------------------
# 3. Example Filter Condition
# ----------------------------------------------------------------------
def high_salary_filter(header, row):
    """
    Returns True if the employee's salary is greater than $70,000.
    This demonstrates filtering by a specific condition.
    """
    # Find the index of the 'Salary' column
    try:
        salary_index = header.index('Salary')
        salary = int(row[salary_index])
        return salary > 70000
    except ValueError:
        print("Warning: 'Salary' column not found or invalid data.")
        return False
    except IndexError:
        # Happens if row is truncated
        return False


# ----------------------------------------------------------------------
# Example Usage and Cleanup
# ----------------------------------------------------------------------
if __name__ == "__main__":
    
    # 1. Setup Mock File
    create_mock_csv(CSV_FILE_NAME, TOTAL_RECORDS)
    
    # 2. Test Case A: Read all records (limit to first 5 for print)
    print("\n--- Test A: Reading ALL Records (First 5) ---")
    all_rows_generator = csv_reader(CSV_FILE_NAME)
    
    count = 0
    for row in all_rows_generator:
        print(row)
        count += 1
        if count >= 5:
            break
            
    # 3. Test Case B: Read and Filter (High Salary)
    print("\n--- Test B: Reading and Filtering for High Salary (> $70k) ---")
    
    high_salary_generator = csv_reader(CSV_FILE_NAME, filter_condition=high_salary_filter)
    
    high_salary_count = 0
    
    # Process the first 10 matching records
    for row in high_salary_generator:
        if high_salary_count < 10:
            print(f"✅ Filtered Match: {row}")
        
        high_salary_count += 1
        
        if high_salary_count >= 10:
            # We can stop early without reading the whole file!
            # The generator automatically closes the file when it is garbage collected or breaks.
            break 
    
    print(f"\nTotal records processed before break: {high_salary_count:,}")
    
    # 4. Cleanup
    try:
        os.remove(CSV_FILE_NAME)
        print(f"Cleanup complete. File '{CSV_FILE_NAME}' removed.")
    except OSError as e:
        print(f"Error during cleanup: {e}")
