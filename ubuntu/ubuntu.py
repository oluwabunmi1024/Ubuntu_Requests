import os
import requests
from urllib.parse import urlparse

def fetch_image():
    try:
        # Prompt user for the image URL
        url = input("Enter the image URL: ").strip()

        # Validate URL
        if not url.startswith(("http://", "https://")):
            print("❌ Invalid URL. Please enter a valid URL starting with http:// or https://")
            return

        # Create directory if it doesn't exist
        folder = "Fetched_Images"
        os.makedirs(folder, exist_ok=True)

        # Extract filename from URL or fallback
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # If URL doesn't end with a file
            filename = "downloaded_image.jpg"

        filepath = os.path.join(folder, filename)

        # Try to download the image
        print(f"📥 Downloading image from {url} ...")
        response = requests.get(url, timeout=10)  # Timeout after 10s
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Save the image
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✅ Image saved successfully at: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format.")
    except requests.exceptions.Timeout:
        print("❌ Connection timed out. Please try again.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching image: {e}")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
