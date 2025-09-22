import requests
import os
import time
from urllib.parse import urlparse
import mimetypes

def fetch_image(url):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)  # ✅ Directory creation
        
        # Fetch the image with streaming
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Check if URL points to an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image'):
            print(f"✗ The URL does not appear to be an image: {url}")
            return
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image"
        
        # Ensure proper extension
        ext = os.path.splitext(filename)[1]
        if not ext:
            ext = mimetypes.guess_extension(content_type) or '.jpg'
            filename += ext
        
        # Add timestamp to avoid overwriting
        timestamp = int(time.time())
        filename = f"{timestamp}_{filename}"
        
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(1024):  # write in 1KB chunks
                f.write(chunk)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for URL {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for URL {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    url = input("Please enter the image URL: ")
    fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
