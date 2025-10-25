import os
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd

def get_mech_name(num):
    """Fetch the mechanism name/title from mech.php?Num=num. Returns the title string or None."""
    base = "https://www.orgmech.co.uk/mech.php?Num={}"
    url = base.format(num)
    try:
        resp = requests.get(url)
    except Exception as e:
        print(f"Error fetching page {num}: {e}")
        return None
    if resp.status_code != 200:
        # page not found or error
        # print(f"Num {num}: status {resp.status_code}")
        return None
    soup = BeautifulSoup(resp.text, "html.parser")
    # The title is often in a <h3> inside a <td colspan="4">
    # Let’s search for h3
    h3 = soup.find("h3")
    if h3 and h3.text.strip():
        title = h3.text.strip()
        return title
    # If no <h3>, maybe there is an <h2> or other marker
    # Also, sometimes the page has "### Title" lines after page header
    # So also look for any <b> or <strong> in a center, etc.
    # As fallback, search for pattern "### " in the text
    txt = resp.text
    # naive fallback
    # for lines in txt.splitlines():
    #     if "###" in lines:
    #         # strip HTML tags
    #         return lines.strip()
    return None

def scrape_all_titles(start, end):
    results = []
    for num in range(start, end + 1):
        name = get_mech_name(num)
        print(f"Num = {num}, Name = {name}")
        results.append({"Num": num, "Title": name})
        time.sleep(0.2)
    return results

def save_to_excel(records, out_filename="mechanism_titles.xlsx"):
    # Use pandas to save to Excel
    df = pd.DataFrame(records)
    df.to_excel(out_filename, index=False)
    print(f"Saved {len(records)} records to {out_filename}")

if __name__ == "__main__":
    recs = scrape_all_titles(0, 626)
    save_to_excel(recs)
