"""
download_images.py
Run this once to download free demo product images.
Usage: python download_images.py
"""

import urllib.request
import os

# Folder where Flask serves static images
IMAGES_DIR = os.path.join("app", "static", "images")
os.makedirs(IMAGES_DIR, exist_ok=True)

# Free images from Unsplash (no API key needed for direct URLs)
IMAGES = {
    "headphones.jpg":  "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80",
    "keyboard.jpg":    "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&q=80",
    "shoes.jpg":       "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80",
    "wallet.jpg":      "https://images.unsplash.com/photo-1627123424574-724758594e93?w=600&q=80",
    "watch.jpg":       "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&q=80",
    "coffee.jpg":      "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=600&q=80",
    "yoga.jpg":        "https://images.unsplash.com/photo-1601925228662-c78e0e2ede84?w=600&q=80",
    "sunglasses.jpg":  "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=600&q=80",
    "default.jpg":     "https://images.unsplash.com/photo-1560343090-f0409e92791a?w=600&q=80",
}

print("Downloading product images...")
for filename, url in IMAGES.items():
    dest = os.path.join(IMAGES_DIR, filename)
    if os.path.exists(dest):
        print(f"  ✓ {filename} already exists, skipping.")
        continue
    try:
        print(f"  ↓ Downloading {filename}...")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as response:
            with open(dest, "wb") as f:
                f.write(response.read())
        print(f"  ✅ {filename} saved.")
    except Exception as e:
        print(f"  ❌ Failed to download {filename}: {e}")

print("\nDone! Restart your Flask server and images will appear.")