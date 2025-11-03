import os
from time import sleep

# Note on the simulated environment:
# In a real-world scenario, you would use libraries like 'Pillow' (PIL) 
# to actually open and process the image file yielded by the generator. 
# We are simulating the file paths and the memory-intensive loading step here.

def lazy_load_images(folder_path):
    """
    Generator that lazily loads (yields paths to) image files from a specified folder.
    
    This function simulates the process of finding image files in a directory 
    and yielding their paths one by one, avoiding loading the actual large 
    image data into memory until needed by the caller.

    Args:
        folder_path (str): The path to the directory containing image files.

    Yields:
        str: The full path to a single image file.
    """
    
    print(f"Generator started. Scanning folder: '{folder_path}'")
    
    # 1. Simulate the contents of a folder
    # In a real app, you'd use os.listdir() and path checks:
    # try:
    #     files = os.listdir(folder_path)
    # except FileNotFoundError:
    #     print(f"Error: Folder not found at {folder_path}")
    #     return

    # Simulated file list for demonstration
    simulated_files = [
        "image_01_mountain.jpg",
        "photo_02_river.png",
        "render_03_city.jpg",
        "thumb_04_forest.png",
        "preview_05_desert.webp",
        "notes.txt", # Non-image file should be skipped
        "image_06_ocean.jpg",
    ]
    
    # Define acceptable image extensions
    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp')

    image_count = 0
    
    for filename in simulated_files: # In a real app, this iterates over os.listdir(folder_path)
        # Check if the file has a common image extension (case-insensitive)
        if filename.lower().endswith(image_extensions):
            image_path = os.path.join(folder_path, filename) # Get the full path
            
            # 2. Yield one image path at a time
            yield image_path
            image_count += 1
            
    print(f"\nGenerator finished. Total {image_count} image paths yielded.")


# ----------------------------------------------------------------------
# Main Execution Block: Consumer of the Generator
# ----------------------------------------------------------------------

# Simulate a folder path
IMAGE_FOLDER = "/path/to/my/large_image_collection"

print("--- Starting Lazy Image Loading Demo ---")

# 3. Display each image sequentially, pausing after each one
image_generator = lazy_load_images(IMAGE_FOLDER)
count = 1

for image_path in image_generator:
    print(f"\n[{count}] Image path yielded by generator: {image_path}")
    
    # SIMULATED IMAGE PROCESSING STEP (The memory-intensive part)
    # In a real application, this is where you would load and display the image:
    # from PIL import Image
    # img = Image.open(image_path)
    # img.show()  # Display the image

    print(f"Processing (Simulated Load)...")
    
    # 3. Pausing until the user decides to continue
    # We use input() to simulate the pause mechanism. 
    # In a non-interactive environment, this line might block or fail, 
    # but it demonstrates the required interactive pausing logic.
    try:
        # Prompt the user to continue to the next image
        input("Press ENTER to load the next image (Ctrl+C to stop)...")
    except EOFError:
        # Handle non-interactive execution gracefully
        print("\n[INFO] End of input reached. Stopping interactive pause.")
        sleep(0.5) # A short delay for demonstration clarity
    except KeyboardInterrupt:
        print("\n\nUser stopped the process. Exiting.")
        break
        
    count += 1
    
print("\n--- Demo Complete ---")
