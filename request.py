import requests

def api_data_fetcher(base_url, page_size=10):
    """
    A generator function that fetches data page by page from a paginated API.

    Args:
        base_url (str): The base API endpoint URL (without pagination parameters).
        page_size (int): The number of items to request per page.

    Yields:
        list: The JSON data (a list of items) for one page.
    """
    page = 1  # Start with the first page
    
    while True:
        # 1. Construct the URL with pagination parameters
        # Note: Pagination parameters (like _page and _limit) vary by API. 
        # JSONPlaceholder uses _page and _limit.
        params = {
            '_page': page,
            '_limit': page_size
        }
        
        print(f"--- Fetching Page {page}... ---")
        
        try:
            # 1. Use requests module to fetch data
            response = requests.get(base_url, params=params)
            response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
            
            page_data = response.json()
            
            # 3. Automatically stop when no more pages are available
            # If the list is empty, we've reached the end of the data.
            if not page_data:
                print("--- End of data reached. Stopping. ---")
                break # Exit the while loop
            
            # 2. Define a generator function that yields one page at a time
            yield page_data
            
            # Prepare for the next page
            page += 1
            
        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error fetching data: {e}")
            break
        except requests.exceptions.RequestException as e:
            print(f"An error occurred during the request: {e}")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break

# ----------------------------------------------------------------------
# Main Execution
# ----------------------------------------------------------------------

API_URL = "https://jsonplaceholder.typicode.com/posts"
ITEMS_PER_PAGE = 5  # Fetch 5 posts per page for this example

print(f"Starting API fetch from: {API_URL}")
print(f"Configured to fetch {ITEMS_PER_PAGE} items per page.")

# 4. Print results one page at a time instead of loading everything at once.
# The generator is only called to fetch the next page when the loop asks for it.
for page_number, page_results in enumerate(api_data_fetcher(API_URL, ITEMS_PER_PAGE), 1):
    print(f"\n===== Displaying Results for Page {page_number} (Total Items: {len(page_results)}) =====")
    
    # Print the title of the first item on the page as a sample
    if page_results:
        print(f"Sample Item Title: '{page_results[0]['title']}'...")
    
    # We could process or store page_results here instead of just printing.
    # Note: For brevity, we don't print ALL data, just the summary.
    
print("\n--- Finished processing all pages. ---")