import os
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scrape_mechanism_page(num, dest_folder, seen_urls):
    base = "https://www.orgmech.co.uk/mech.php?Num={}"
    url = base.format(num)
    try:
        resp = requests.get(url)
    except Exception as e:
        print(f"Error fetching page {num}: {e}")
        return False
    if resp.status_code != 200:
        print(f"Page {num} returned status {resp.status_code}")
        return False
    soup = BeautifulSoup(resp.text, "html.parser")
    imgs = soup.find_all("img")
    if not imgs:
        print(f"No <img> tags on page {num}")
        return False
    any_saved = False
    for idx, img in enumerate(imgs):
        src = img.get("src")
        if not src:
            src = img.get("data-src") or img.get("data-original")
        if not src:
            continue
        img_url = urljoin(url, src)
        if img_url in seen_urls:
            continue
        seen_urls.add(img_url)
        # derive extension
        _, ext = os.path.splitext(img_url)
        if not ext:
            ext = ".png"
        fname = f"mech_{num}_{idx}{ext}"
        outpath = os.path.join(dest_folder, fname)
        try:
            r2 = requests.get(img_url)
            if r2.status_code == 200:
                with open(outpath, "wb") as f:
                    f.write(r2.content)
                print(f"[{num}] Saved {img_url} → {fname}")
                any_saved = True
            else:
                print(f"[{num}] Failed downloading image {img_url}, status {r2.status_code}")
        except Exception as e:
            print(f"[{num}] Exception downloading {img_url}: {e}")
    return any_saved

def scrape_range(start, end, dest_folder="orgmech_images"):
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)
    seen = set()
    for num in range(start, end + 1):
        print(f"Processing Num = {num}")
        ok = scrape_mechanism_page(num, dest_folder, seen)
        if not ok:
            print(f"No images found or page error at Num = {num}")
        # optional delay (be polite)
        time.sleep(0.3)

if __name__ == "__main__":
    scrape_range(0, 626, dest_folder="orgmech_images_full")
