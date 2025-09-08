
import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # 1. Ask the user for the image URL
    url = input("🌍 Please enter an image URL: ").strip()

    try:
        # 2. Try to fetch the image from the internet
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors (like 404)

        # 3. Create the "Fetched_Images" directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # 4. Extract a filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename is found, give a default name
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # 5. Save the image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image saved successfully as: {filepath}")

    # ---- Error handling ----
    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"❌ Connection error: {err}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# ---- Main program ----
if __name__ == "__main__":
    print("Ubuntu Image Fetcher - 'I am because we are'")
    fetch_image()