import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url: str) -> str:
    """Extract filename from URL or generate one based on hash if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename or "." not in filename:  
        # If no valid filename, create one using hash of the URL
        filename = f"image_{hashlib.md5(url.encode()).hexdigest()}.jpg"
    return filename

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get input (support multiple URLs separated by spaces)
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    downloaded_files = set()  # To prevent duplicates

    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for bad status codes

            # Precaution: check Content-Type header
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Extract filename
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)

            # Prevent duplicate downloads
            if filename in downloaded_files or os.path.exists(filepath):
                print(f"⚠ Skipped duplicate: {filename}")
                continue

            # Save the image in binary mode
            with open(filepath, 'wb') as f:
                f.write(response.content)

            downloaded_files.add(filename)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An unexpected error occurred: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
