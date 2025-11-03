import itertools
import random
import time

# --- Mock Data Source ---
# This class simulates a database connection or a file handle for a large dataset.
# It uses a generator internally to produce records one by one, simulating 
# reading from disk, thus keeping memory usage low for the entire dataset.
class MockLargeDataset:
    """A simulated source for a very large dataset of student records."""
    def __init__(self, total_records=100):
        self.total_records = total_records
        self.current_record = 0
        print(f"--- Mock dataset initialized: {total_records} total records ---")

    def __iter__(self):
        """Allows iterating over individual records."""
        return self
    
    def __next__(self):
        """Yields the next single record, simulating reading one line/record."""
        if self.current_record >= self.total_records:
            raise StopIteration
        
        # Simulate generating a student record
        record_id = self.current_record + 1
        name = f"Student_{record_id:04d}"
        score = random.randint(60, 100)
        
        self.current_record += 1
        return {'id': record_id, 'name': name, 'score': score}

# ----------------------------------------------------------------------
# 1. BatchDataIterator Class Implementation
# ----------------------------------------------------------------------
class BatchDataIterator:
    """
    An iterator that wraps a single-record data source (like MockLargeDataset)
    to yield data in specified batches (N records at a time).
    """
    def __init__(self, data_source, batch_size=10):
        """
        Initializes the iterator.
        
        Args:
            data_source: An iterable object (like MockLargeDataset or a file iterator)
                         that yields individual records.
            batch_size (int): The number of records to return in each batch (N).
        """
        self.data_iterator = iter(data_source)
        self.batch_size = batch_size
        self.batch_counter = 0

    def __iter__(self):
        """Returns the iterator object itself."""
        return self

    def __next__(self):
        """
        Reads records from the underlying data source one by one until a full 
        batch is formed, then yields the batch.
        """
        batch = []
        
        # Use itertools.islice to efficiently read N elements from the inner iterator
        # This prevents loading the entire dataset into memory at any point.
        # islice stops reading automatically when the underlying iterator (data_iterator)
        # raises StopIteration.
        batch = list(itertools.islice(self.data_iterator, self.batch_size))
        
        if not batch:
            # 3. If the list is empty, the underlying data source is exhausted.
            raise StopIteration
        
        self.batch_counter += 1
        return batch

# ----------------------------------------------------------------------
# Example Usage and Simulation
# ----------------------------------------------------------------------
if __name__ == "__main__":
    
    TOTAL_RECORDS = 55
    BATCH_SIZE = 10
    
    # 1. Initialize the single-record data source
    data_source = MockLargeDataset(total_records=TOTAL_RECORDS)

    # 2. Initialize the batch processor (iterator)
    batch_processor = BatchDataIterator(data_source, batch_size=BATCH_SIZE)

    print(f"\nProcessing large dataset of {TOTAL_RECORDS} records in batches of {BATCH_SIZE}...")
    
    # Iterate over the batch processor
    try:
        for batch in batch_processor:
            # Simulate processing time for the batch
            time.sleep(0.01) 
            
            print(f"\n--- Batch {batch_processor.batch_counter} loaded ---")
            print(f"Records: {len(batch)}")
            
            # Example Processing: Calculate average score for the batch
            total_score = sum(record['score'] for record in batch)
            avg_score = total_score / len(batch)
            
            print(f"Avg Score in Batch: {avg_score:.2f}")
            print(f"First record ID: {batch[0]['id']}, Last record ID: {batch[-1]['id']}")

    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

    print("\n--- Processing Complete: Iterator stopped gracefully. ---")

# --- Verification ---
# Expected Output: 5 full batches (10 records each) and 1 final partial batch (5 records)
# Total batches: 6
# Total records processed: 6 * 10 (except last batch) = 55
