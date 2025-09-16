import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    url = input("Enter the image URL: ").strip()
    
    if not url:
        print("Error: No URL provided.")
        return
    
    try:
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()
        
        content_type = response.headers.get('content-type', '')
        if 'image' not in content_type:
            print("Error: URL does not point to an image.")
            return
        
        os.makedirs("Fetched_images", exist_ok=True)
        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            filename = "downloaded_image"
        
        if '.' not in filename:
            extension = content_type.split('/')[-1]
            filename = f"{filename}.{extension}"
        
        filepath = os.path.join("Fetched_images", filename)
        
        counter = 1
        base_name, ext = os.path.splitext(filepath)
        while os.path.exists(filepath):
            filepath = f"{base_name}_{counter}{ext}"
            counter += 1
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Image successfully saved as: {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if _name_ == "_main_":
    main()
