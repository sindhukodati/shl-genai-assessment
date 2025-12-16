import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE = "https://www.shl.com"
CATALOG = "https://www.shl.com/solutions/products/product-catalog/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_shl_catalog():
    res = requests.get(CATALOG, headers=HEADERS, timeout=30)
    soup = BeautifulSoup(res.text, "html.parser")

    # Step 1: Collect product links (first-level)
    links = set()
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/products/" in href and "solution" not in href.lower():
            links.add(urljoin(BASE, href))

    print("Found initial links:", len(links))

    data = []

    # Step 2: Visit each product page
    for url in links:
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            s = BeautifulSoup(r.text, "html.parser")

            title = s.find("h1")
            desc = s.find("meta", {"name": "description"})

            data.append({
                "name": title.text.strip() if title else url.split("/")[-1],
                "description": desc["content"] if desc else "",
                "url": url
            })
        except:
            continue

    df = pd.DataFrame(data)
    df.drop_duplicates(subset=["url"], inplace=True)
    df.to_csv("data/shl_catalog_raw.csv", index=False)

    print(f"Scraped: {len(df)} assessments")

if __name__ == "__main__":
    scrape_shl_catalog()
