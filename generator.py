import sys
import csv
import os 
from typing import List, Dict, Any, Union

# Define the file path and CSV header
SCORE_FILE = "scores.csv"
HEADER = ["Name", "Subject", "Score"]

# --- 0. Infinite Fibonacci Generator ---

def fibonacci_generator():
    """
    Generates an infinite sequence of Fibonacci numbers using a generator (yield).
    This avoids storing the entire sequence in memory.
    """
    # Initialize the first two numbers
    a, b = 0, 1
    
    # Yield the first two numbers
    yield a
    yield b
    
    # Generate the rest of the sequence infinitely
    while True:
        a, b = b, a + b
        yield b

# --- 1. Custom Pagination Iterator ---

class PaginationIterator:
    """
    A custom iterator for paginating a list of items, supporting both
    forward (__next__) and backward (prev) navigation.
    """
    def __init__(self, items: List[Dict[str, Any]], page_size: int = 5):
        self.items = items
        self.page_size = page_size
        self.num_items = len(items)
        # Calculate total pages, rounding up
        self.total_pages = (self.num_items + self.page_size - 1) // self.page_size
        
        # current_page_index tracks the index of the *next* page to be shown.
        # Initializing to 0 means the first call to __next__ will show index 0 (page 1).
        self.current_page_index = 0 

    def __iter__(self):
        return self

    def _get_page_slice(self, page_index: int):
        """Returns the slice of items for a given 0-based page index."""
        start = page_index * self.page_size
        # Ensure we don't exceed the number of items
        end = min(start + self.page_size, self.num_items)
        # Returns (items_for_page, current_page_number, total_pages)
        return self.items[start:end], page_index + 1, self.total_pages

    def __next__(self):
        """Moves to the next page and returns its content."""
        if self.current_page_index >= self.total_pages:
            self.current_page_index = self.total_pages # Lock at the end
            raise StopIteration
        
        page_slice, current_num, total_num = self._get_page_slice(self.current_page_index)
        self.current_page_index += 1 # Advance index for the next call
        return page_slice, current_num, total_num

    def prev(self):
        """Moves to the previous page and returns its content."""
        # Index tracks the *next* page. If index is 1, it means page 1 was just shown.
        if self.current_page_index <= 1:
            # If index is 0 or 1, we are already at or before the first page
            raise StopIteration # Reached the beginning
        
        # Step back twice: one to undo the last __next__ increment, one more to the previous page index
        self.current_page_index -= 2 
        
        page_slice, current_num, total_num = self._get_page_slice(self.current_page_index)
        self.current_page_index += 1 # Advance index for the next call
        return page_slice, current_num, total_num

    def peek_current(self):
        """Allows peeking at the last page that was successfully returned."""
        # The index is one greater than the index of the page just shown.
        page_index_to_peek = max(0, self.current_page_index - 1)
        return self._get_page_slice(page_index_to_peek)

# --- 2. Custom File Reader Iterator (Lazy Loading) ---

class FileReaderIterator:
    """
    Reads a file in chunks of N lines, implementing lazy loading 
    using the iterator protocol (__iter__ and __next__).
    """
    def __init__(self, filepath: str, chunk_size: int = 10):
        self.filepath = filepath
        self.chunk_size = chunk_size
        self.file_handle = None

    def __iter__(self):
        """Opens the file when iteration begins."""
        try:
            self.file_handle = open(self.filepath, 'r')
        except FileNotFoundError:
            # If the file doesn't exist, iteration must immediately stop
            print(f"🔴 File not found: {self.filepath}")
            raise StopIteration
        except Exception as e:
            print(f"🔴 Error opening file: {e}")
            raise StopIteration
            
        return self

    def __next__(self):
        """Reads the next chunk of lines."""
        if self.file_handle is None:
            # Should not happen if __iter__ was called, but acts as a safety measure
            raise StopIteration 

        lines = []
        # Read lines one by one up to the chunk size (N)
        for _ in range(self.chunk_size):
            line = self.file_handle.readline()
            if not line:
                break # End of file reached
            lines.append(line.rstrip('\n'))

        if not lines:
            # If no lines were read (EOF reached on the first line read of this call)
            self.file_handle.close() # Close the file handle
            raise StopIteration

        return lines

# --- 3. Quiz Score Manager System Class ---

class QuizScoreManager:
    """Manages adding, viewing, and searching student quiz scores, storing data in a CSV file."""
    
    def __init__(self):
        self.file_path = SCORE_FILE
        self.header = HEADER

    def _get_validated_int_input(self, prompt: str) -> int:
        """Helper to safely get an integer score (0-100), raising ValueError on failure."""
        input_str = input(prompt).strip()
        try:
            score = int(input_str)
            if not 0 <= score <= 100:
                raise ValueError("Score must be between 0 and 100.")
            return score
        except ValueError:
            raise ValueError("Invalid score. Please enter a whole number between 0 and 100.")

    def _load_all_scores(self) -> List[Dict[str, str]]:
        """Helper to load all scores from the file into a list."""
        try:
            with open(self.file_path, 'r', newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                return list(reader)
        except FileNotFoundError:
            return []
        except Exception as e:
            print(f"🔴 ERROR reading file: {e}")
            return []

    def _display_page(self, scores: List[Dict[str, str]], current_num: int, total_num: int):
        """Helper to format and display a single page of scores."""
        print("\n" + "="*43)
        print(f"| {'Page':<18} {current_num}/{total_num} {'|':<18}")
        print("-" * 43)
        print(f"{'Name':<20} | {'Subject':<15} | {'Score':<5}")
        print("-" * 43)
        
        for row in scores:
            name = row.get("Name", "N/A")
            subject = row.get("Subject", "N/A")
            score = row.get("Score", "N/A")
            print(f"{name:<20} | {subject:<15} | {score:<5}")
        print("=" * 43)

    def add_score(self):
        """
        Gathers score details from the user and appends the record to the CSV file.
        """
        print("\n--- Enter New Quiz Score ---")
        name = input("Enter student name: ").strip()
        subject = input("Enter subject: ").strip()
        
        if not name or not subject:
            print("❌ Name and Subject cannot be empty.")
            return

        try:
            # Input and validate Score (ValueError handling)
            score = self._get_validated_int_input("Enter score (0-100): ")
        except ValueError as e:
            print(f"🔴 INPUT ERROR: {e}")
            return
        
        record = {'Name': name, 'Subject': subject, 'Score': score}

        # Write to CSV file (appending mode 'a')
        try:
            # Check if file is new/empty to decide whether to write header
            file_exists = os.path.exists(self.file_path)
            write_header = not file_exists or os.path.getsize(self.file_path) == 0
            
            with open(self.file_path, 'a', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.header)
                
                if write_header:
                    writer.writeheader()
                    
                writer.writerow(record)
                
            print(f"✅ Score added for {name} in {subject}: {score}")
        except IOError as e:
            print(f"🔴 FILE ERROR: Could not write to {self.file_path}. {e}")


    def view_scores(self):
        """
        Reads all scores from the CSV file and displays them neatly (Unpaginated).
        """
        print("\n--- All Recorded Scores (Unpaginated) ---")
        try:
            scores = self._load_all_scores()
            
            if not scores:
                print(f"No scores recorded yet in {self.file_path}.")
                return

            # Print header
            print(f"{'Name':<20} | {'Subject':<15} | {'Score':<5}")
            print("-" * 43)
            
            for row in scores:
                # Handle case where a line might be corrupted or missing keys
                name = row.get("Name", "N/A")
                subject = row.get("Subject", "N/A")
                score = row.get("Score", "N/A")
                print(f"{name:<20} | {subject:<15} | {score:<5}")
                        
        except Exception as e:
            print(f"🔴 ERROR reading file: {e}")


    def view_scores_paginated(self):
        """Allows users to view scores page by page using the PaginationIterator."""
        all_scores = self._load_all_scores()
        
        if not all_scores:
            print(f"No scores recorded yet to paginate in {self.file_path}.")
            return

        PAGE_SIZE = 5
        score_iterator = PaginationIterator(all_scores, PAGE_SIZE)
        
        print("\n--- Paginated Score Viewer (Type 'N' for next, 'P' for previous, 'X' to exit) ---")
        
        # Start by getting the first page
        try:
            current_page, current_num, total_num = next(score_iterator)
        except StopIteration:
             print("No records available to display.")
             return

        while True:
            # Display current page
            self._display_page(current_page, current_num, total_num)
            
            command = input("Command (N/P/X): ").strip().lower()
            
            if command == 'x':
                print("Exiting paginated view.")
                break
            
            elif command == 'n':
                try:
                    current_page, current_num, total_num = next(score_iterator)
                except StopIteration:
                    # If StopIteration is raised, we peek the last successful page
                    current_page, current_num, total_num = score_iterator.peek_current() 
                    print(f"ℹ️ You are already on the last page ({current_num}/{total_num}).")

            elif command == 'p':
                try:
                    current_page, current_num, total_num = score_iterator.prev()
                except StopIteration:
                    # If StopIteration is raised, we peek the first successful page
                    current_page, current_num, total_num = score_iterator.peek_current()
                    print(f"ℹ️ You are already on the first page (1/{total_num}).")
            
            else:
                print("❌ Invalid command. Use 'N', 'P', or 'X'.")
    

    def search_score_by_name(self):
        """
        Searches the CSV file for scores belonging to a specific student name.
        """
        print("\n--- Search Student Score ---")
        search_name = input("Enter student name to search: ").strip()
        if not search_name:
            print("❌ Search name cannot be empty.")
            return

        found_scores = []
        try:
            # Use the helper to load data
            scores = self._load_all_scores()
            
            for row in scores:
                # Case-insensitive search
                if row.get('Name', '').strip().lower() == search_name.lower():
                    found_scores.append(row)
        
        except Exception as e:
            print(f"🔴 ERROR searching file: {e}")
            return
            
        if found_scores:
            print(f"\n✅ Scores found for '{search_name}':")
            # Print search results header
            print(f"{'Subject':<15} | {'Score':<5}")
            print("-" * 23)
            for score_record in found_scores:
                 print(f"{score_record['Subject']:<15} | {score_record['Score']:<5}")
        else:
            print(f"❌ No scores found for student '{search_name}'.")

    def demonstrate_file_reader(self):
        """Demonstrates the FileReaderIterator by reading the scores file in chunks."""
        N = 5 # Chunk size
        print(f"\n--- Demonstrating FileReaderIterator (Reading {self.file_path} in chunks of {N} lines) ---")
        print("Note: Output includes CSV header as it reads raw lines.")
        
        chunk_number = 1
        try:
            # Create the iterator instance
            reader = FileReaderIterator(self.file_path, N)
            
            # Start iterating through the file chunks
            for chunk in reader:
                print(f"\n===== CHUNK {chunk_number} (Lines read: {len(chunk)}) =====")
                for line in chunk:
                    # Display the raw line read from the file (excluding newline)
                    print(f"| {line}")
                chunk_number += 1
                
        except StopIteration:
            # This is handled within the loop, but catching here ensures a clean exit
             print("\nEnd of file reached.")
        except Exception as e:
            # Catch any unexpected errors during iteration setup
            print(f"🔴 AN UNEXPECTED ERROR OCCURRED: {e}")
            
        if chunk_number == 1:
            print(f"ℹ️ File {self.file_path} is empty or was not found/opened.")

    def demonstrate_fibonacci(self):
        """Demonstrates the infinite Fibonacci generator."""
        print("\n--- Demonstrating Infinite Fibonacci Generator (Lazy Loading) ---")
        
        try:
            num_to_generate_str = input("How many Fibonacci numbers do you want to see? ")
            if not num_to_generate_str.isdigit():
                 print("❌ Invalid input. Please enter a whole number.")
                 return
                 
            num_to_generate = int(num_to_generate_str)

            if num_to_generate <= 0:
                print("Generator demonstration cancelled.")
                return
        except ValueError:
            print("❌ Invalid input. Please enter a whole number.")
            return

        print(f"\n✅ Generating the first {num_to_generate} Fibonacci numbers:")
        
        # Initialize the generator
        fib_gen = fibonacci_generator()
        
        fib_numbers = []
        # Use next() to pull values from the generator one at a time
        for _ in range(num_to_generate):
            try:
                fib_numbers.append(str(next(fib_gen)))
            except StopIteration:
                # Should not be reached for an infinite generator, but included for robustness
                break

        print(", ".join(fib_numbers))
        print("--- Generator Demonstration Complete ---")


# --- 4. Main Application CLI ---

def main():
    """Runs the main command-line interface for the Quiz Score Manager."""
    manager = QuizScoreManager()
    
    while True:
        print("\n" + "="*50)
        print("         📝 QUIZ SCORE MANAGER 💯")
        print("="*50)
        print("1. Enter New Quiz Score")
        print("2. View All Stored Scores (Unpaginated)")
        print("3. View Scores (Paginated)")
        print("4. Search Score by Student Name")
        print("5. Demonstrate File Reader (Chunked)")
        print("6. Demonstrate Fibonacci Generator")
        print("Q. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print(f"Data saved in {manager.file_path}. Goodbye!")
            sys.exit(0)
        
        elif choice == '1':
            manager.add_score()
            
        elif choice == '2':
            manager.view_scores()
            
        elif choice == '3':
            manager.view_scores_paginated()
            
        elif choice == '4':
            manager.search_score_by_name()
            
        elif choice == '5':
            manager.demonstrate_file_reader()
            
        elif choice == '6':
            manager.demonstrate_fibonacci()
            
        else:
            print("❌ Invalid choice. Please select an option from 1-6 or 'Q'.")

if __name__ == "__main__":
    main()
