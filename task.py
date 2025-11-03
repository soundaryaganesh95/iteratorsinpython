import itertools
import random
import string
import os

# Create a dummy file for file-based exercises (11, 21, 32)
FILE_NAME = "sample_data.txt"
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        f.write("Line 1: This is a regular message.\n")
        f.write("Line 2: ERROR: File not found.\n")
        f.write("Line 3: Data processed successfully.\n")
        f.write("Line 4: WARNING: Low memory.\n")
        f.write("Line 5: ERROR: Connection lost.\n")
        f.write("Line 6: Another normal log entry.\n")

print("="*60)
print("🚀 Iterator and Generator Exercises - Combined Code")
print("="*60)

# ====================================================================
# A. Custom Iterator Implementations (Exercises 1, 3, 4, 6, 7, 8, 9, 10, 13)
# ====================================================================

## 1. Custom Iterator: Numbers from 1 to 10
class SimpleRangeIterator:
    """Iterates over numbers from 1 to 10."""
    def __init__(self):
        self.current = 1
        self.limit = 10

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        num = self.current
        self.current += 1
        return num

## 3. Reverse Iterator
class ReverseStringIterator:
    """Iterates over a string in reverse order."""
    def __init__(self, data):
        self.data = data
        self.index = len(data) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration
        char = self.data[self.index]
        self.index -= 1
        return char

## 4. Iterator for Even Numbers (1 to 20)
class EvenNumberIterator:
    """Returns only even numbers from 1 to 20."""
    def __init__(self, start=1, end=20):
        self.current = start
        self.end = end
        # Find the first even number at or after start
        if self.current % 2 != 0:
            self.current += 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        num = self.current
        self.current += 2 # Jump to the next even number
        return num

## 6. Countdown Iterator
class CountdownIterator:
    """Counts down from a given number to 1."""
    def __init__(self, start_num):
        self.current = start_num

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 1:
            raise StopIteration
        num = self.current
        self.current -= 1
        return num

## 7. Custom Step Iterator
class CustomStepIterator:
    """Iterates over a range with a custom step size."""
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        num = self.current
        self.current += self.step
        return num

## 8. Circular Iterator
class CircularIterator:
    """Repeats elements indefinitely."""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        # Prevent error if data is empty
        if not self.data:
            raise StopIteration
            
        item = self.data[self.index % len(self.data)]
        self.index += 1
        return item

## 9. Prime Number Iterator
class PrimeIterator:
    """Generates prime numbers up to a given limit."""
    def __init__(self, limit):
        self.limit = limit
        self.current = 2

    def __iter__(self):
        return self

    def _is_prime(self, n):
        if n < 2: return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    def __next__(self):
        while self.current <= self.limit:
            if self._is_prime(self.current):
                prime = self.current
                self.current += 1
                return prime
            self.current += 1
        raise StopIteration

## 10. Fibonacci Sequence Iterator
class FibonacciIterator:
    """Generates Fibonacci numbers up to a given limit."""
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a > self.limit:
            raise StopIteration
        
        current_fib = self.a
        self.a, self.b = self.b, self.a + self.b
        return current_fib

## 13. Pagination Iterator for Large Data Processing
class PaginationIterator:
    """Returns data from a large dataset in pages of 5 items."""
    def __init__(self, dataset, page_size=5):
        self.dataset = dataset
        self.page_size = page_size
        self.start_index = 0

    def __iter__(self):
        return self

    def __next__(self):
        end_index = self.start_index + self.page_size
        page = self.dataset[self.start_index:end_index]
        
        if not page:
            raise StopIteration
        
        self.start_index = end_index
        return page

# ====================================================================
# B. Manual Iteration Examples (Exercises 2, 5)
# ====================================================================

def manual_iteration_examples():
    print("\n--- B. Manual Iteration Examples (iter() and next()) ---")
    
    # 2. Iterate Over a List Using an Iterator
    colors = ["Red", "Green", "Blue", "Yellow"]
    print(f"2. Manually iterating over list: {colors}")
    color_it = iter(colors)
    print(f"   First: {next(color_it)}")
    print(f"   Second: {next(color_it)}")
    
    # 5. Manually Iterate Over a Tuple
    names = ("Alice", "Bob", "Charlie")
    print(f"5. Manually iterating over tuple: {names}")
    name_it = iter(names)
    print(f"   First: {next(name_it)}")
    print(f"   Second: {next(name_it)}")

# ====================================================================
# C. Generator Implementations (Exercises 14-39)
# ====================================================================

## 14 & 27. Simple Generator (1 to 10 / 1 to 5)
def simple_number_generator(limit):
    """Yields numbers from 1 up to the given limit."""
    for i in range(1, limit + 1):
        yield i

## 15 & 30. Even/Odd Number Generators (1 to 50)
def even_number_generator(limit):
    """Yields even numbers between 1 and the limit."""
    for i in range(2, limit + 1, 2):
        yield i

def odd_number_generator(limit):
    """Yields odd numbers between 1 and the limit."""
    for i in range(1, limit + 1, 2):
        yield i

## 16 & 28. Squares Generator
def squares_generator(limit):
    """Yields squares of numbers from 1 to the limit."""
    for i in range(1, limit + 1):
        yield i * i

## 17. Prime Number Generator (First N)
def prime_number_generator_n(N):
    """Yields the first N prime numbers."""
    def _is_prime(n):
        if n < 2: return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0: return False
        return True
    
    count = 0
    num = 2
    while count < N:
        if _is_prime(num):
            yield num
            count += 1
        num += 1

## 18. Character Generator
def char_generator(s):
    """Yields characters of a given string one by one."""
    for char in s:
        yield char

## 19 & 29. Fibonacci Sequence Generator
def fibonacci_generator(limit=None):
    """Generates Fibonacci numbers up to a limit or infinitely."""
    a, b = 0, 1
    while True:
        if limit is not None and a > limit:
            break
        yield a
        a, b = b, a + b
        if limit is None and a > 1_000_000_000: # Safety break for infinite
             break

## 20. Countdown Generator
def countdown_generator(start_num):
    """Counts down from a given number to zero."""
    for i in range(start_num, -1, -1):
        yield i

## 21, 32. File Line Reader Generator
def file_line_reader_generator(filepath):
    """Reads lines from a text file one by one."""
    try:
        with open(filepath, 'r') as f:
            for line in f:
                yield line.strip()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")

## 22. Random Password Generator
def password_generator(length=10):
    """Generates random passwords continuously."""
    chars = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = ''.join(random.choice(chars) for _ in range(length))
        yield password

## 23. Alternating Positive/Negative Numbers Generator
def alternating_numbers_generator():
    """Continuously yields alternating positive and negative numbers."""
    i = 1
    while True:
        yield i
        yield -i
        i += 1

## 24. Log File Reader Generator (Error Filter)
def log_error_filter_generator(filepath):
    """Filters and returns only error messages from a log file."""
    for line in file_line_reader_generator(filepath):
        if "ERROR:" in line.upper():
            yield line

## 25. Triangular Number Generator
def triangular_number_generator():
    """Yields numbers following the triangular number sequence (1, 3, 6, 10, ...)."""
    n = 1
    current_sum = 0
    while True:
        current_sum += n
        yield current_sum
        n += 1

## 26. Unique Session ID Generator
def session_id_generator():
    """Produces unique session IDs (simplified UUID for example)."""
    import uuid
    while True:
        yield str(uuid.uuid4())

## 31. String Length Generator
def string_length_generator(str_list):
    """Yields each string's length from a list."""
    for s in str_list:
        yield len(s)

## 33. Prime Number Generator (Up to Limit)
def prime_number_generator_limit(limit):
    """Yields prime numbers up to a given limit."""
    def _is_prime(n):
        if n < 2: return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0: return False
        return True
    
    for num in range(2, limit + 1):
        if _is_prime(num):
            yield num

## 34. Custom Range Generator
def custom_range_generator(stop, start=0, step=1):
    """Mimics range() behavior with start, stop, and step."""
    current = start
    while current < stop:
        yield current
        current += step

## 35. Uppercase Word Generator
def uppercase_word_generator(word_list):
    """Converts a list of words into uppercase one at a time."""
    for word in word_list:
        yield word.upper()

## 36. API Pagination Generator (Mock)
def api_pagination_generator(endpoint, max_pages=3):
    """Simulates fetching data from an API page by page."""
    page = 1
    while page <= max_pages:
        # Mock API call: In a real app, you'd use requests.get(...) here
        print(f"   [API Mock] Fetching data for {endpoint}, Page {page}...")
        mock_data = f"Data for Page {page}"
        yield mock_data
        page += 1

## 37. Infinite Number Sequence Generator
def infinite_number_generator(start=1):
    """Generates an infinite sequence of numbers incrementing by 1."""
    i = start
    while True:
        yield i
        i += 1

## 38. Alternating Values Generator
def alternating_value_generator(val1, val2):
    """Continuously alternates between two values."""
    while True:
        yield val1
        yield val2

## 39. Dice Roll Generator
def dice_roll_generator():
    """Simulates the rolling of a dice, yielding random values between 1 and 6."""
    while True:
        yield random.randint(1, 6)

# ====================================================================
# D. Execution and Testing
# ====================================================================

# -----------------
# Section A Tests: Custom Iterators
# -----------------
print("\n--- Section A: Custom Iterator Tests ---")

# 1. Simple Range Iterator
print("\n1. SimpleRangeIterator (1 to 10):", list(SimpleRangeIterator()))

# 3. Reverse Iterator
print("3. ReverseStringIterator ('Python'):", list(ReverseStringIterator("Python")))

# 4. Even Number Iterator
print("4. EvenNumberIterator (1 to 20):", list(EvenNumberIterator()))

# 6. Countdown Iterator
print("6. CountdownIterator (10 to 1):", list(CountdownIterator(10)))

# 7. Custom Step Iterator
print("7. CustomStepIterator (0 to 10, step 3):", list(CustomStepIterator(0, 10, 3)))

# 9. Prime Number Iterator
print("9. PrimeIterator (up to 50):", list(PrimeIterator(50)))

# 10. Fibonacci Sequence Iterator
print("10. FibonacciIterator (up to 50):", list(FibonacciIterator(50)))

# 13. Pagination Iterator
large_data = list(range(1, 26)) # 25 items
page_it = PaginationIterator(large_data)
print("\n13. PaginationIterator (Page Size 5):")
for i, page in enumerate(page_it):
    print(f"    Page {i+1}: {page}")

# 8. Circular Iterator (Manual stop after 7 elements for testing)
print("\n8. CircularIterator (['A', 'B', 'C']):")
circular_it = CircularIterator(["A", "B", "C"])
cycle_list = [next(circular_it) for _ in range(7)]
print(f"    First 7 elements: {cycle_list}")


# -----------------
# Section B Tests: Manual Iteration
# -----------------
manual_iteration_examples()


# -----------------
# Section C Tests: Generators
# -----------------
print("\n\n--- Section C: Generator Tests ---")

# 14/27. Simple Number Generator
print(f"14/27. Simple Number Generator (1 to 10): {list(simple_number_generator(10))}")

# 15. Even Number Generator
print(f"15. Even Number Generator (1 to 50, first 5): {list(itertools.islice(even_number_generator(50), 5))}")

# 16/28. Squares Generator
print(f"16/28. Squares Generator (1 to 10): {list(squares_generator(10))}")

# 17. Prime Number Generator (First N)
print(f"17. Prime Number Generator (First 7 Primes): {list(prime_number_generator_n(7))}")

# 18. Character Generator
print(f"18. Character Generator ('Hello'): {list(char_generator('Hello'))}")

# 19/29. Fibonacci Sequence Generator
print(f"19/29. Fibonacci Generator (up to 100): {list(fibonacci_generator(100))}")

# 20. Countdown Generator
print(f"20. Countdown Generator (5 to 0): {list(countdown_generator(5))}")

# 21/32. File Line Reader Generator
print(f"\n21/32. File Line Reader Generator ({FILE_NAME}):")
for line in file_line_reader_generator(FILE_NAME):
    print(f"   Line: {line}")

# 24. Log File Reader Generator (Error Filter)
print(f"\n24. Log Error Filter Generator ({FILE_NAME}):")
for error in log_error_filter_generator(FILE_NAME):
    print(f"   Error: {error}")

# 22. Random Password Generator (First 3)
password_gen = password_generator()
print("\n22. Random Password Generator (First 3):")
print(f"   1: {next(password_gen)}")
print(f"   2: {next(password_gen)}")
print(f"   3: {next(password_gen)}")

# 23. Alternating Positive/Negative Numbers Generator
alternating_gen = alternating_numbers_generator()
print(f"23. Alternating Numbers (First 6): {list(next(alternating_gen) for _ in range(6))}")

# 25. Triangular Number Generator
tri_gen = triangular_number_generator()
print(f"25. Triangular Numbers (First 5): {list(next(tri_gen) for _ in range(5))}")

# 26. Unique Session ID Generator
session_gen = session_id_generator()
print("\n26. Unique Session ID Generator (First 2):")
print(f"   ID 1: {next(session_gen)}")
print(f"   ID 2: {next(session_gen)}")

# 30. Odd Number Generator
print(f"30. Odd Number Generator (1 to 50, first 5): {list(itertools.islice(odd_number_generator(50), 5))}")

# 31. String Length Generator
word_list = ["apple", "banana", "kiwi"]
print(f"31. String Length Generator ({word_list}): {list(string_length_generator(word_list))}")

# 33. Prime Number Generator (Up to Limit)
print(f"33. Prime Number Generator (up to 20): {list(prime_number_generator_limit(20))}")

# 34. Custom Range Generator
print(f"34. Custom Range Generator (0 to 15, step 4): {list(custom_range_generator(15, step=4))}")

# 35. Uppercase Word Generator
print(f"35. Uppercase Word Generator (['test', 'data']): {list(uppercase_word_generator(['test', 'data']))}")

# 36. API Pagination Generator (Mock)
print("\n36. API Pagination Generator (Mock):")
for page_data in api_pagination_generator("stock_prices"):
    print(f"   Received: {page_data}")

# 37. Infinite Number Sequence Generator
inf_gen = infinite_number_generator()
print(f"\n37. Infinite Number Generator (First 5): {list(next(inf_gen) for _ in range(5))}")

# 38. Alternating Values Generator
alt_val_gen = alternating_value_generator("ON", "OFF")
print(f"38. Alternating Values ('ON', 'OFF', First 6): {list(next(alt_val_gen) for _ in range(6))}")

# 39. Dice Roll Generator
dice_gen = dice_roll_generator()
print(f"39. Dice Roll Generator (3 Rolls): {list(next(dice_gen) for _ in range(3))}")

print("\n" + "="*60)
print("✅ All exercises complete.")

# Clean up the dummy file
os.remove(FILE_NAME)