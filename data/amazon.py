import asyncio
import random
from pathlib import Path
from downloader import download_html
from parser import parse_products
from catalog_builder import save_catalog
from aiolimiter import AsyncLimiter

def main():
    search_terms = [
    "iphone",
    "samsung phone",
    "laptop",
    "tablet",
    "smart watch",
    "headphones",
    "speakers",
    "camera",
    "keyboard",
    "mouse"
    ]

    base_url = "https://www.amazon.in/s?k={}"
    urls = [base_url.format(term.replace(" ", "+")) for term in search_terms]

    cache_dir = Path("cache/amazon")
    cache_dir.mkdir(parents=True, exist_ok=True)

    settings = {
        "max_tcp_connections": 1,
        "headers": {
            "user-agent": "Mozilla/5.0",
            "accept-language": "en"
        },
        "cache_dir": cache_dir,
        "output_path": "iphone.html",
        "rate": AsyncLimiter(1, 60)
    }

    all_products = []

    for url in urls:
        html = asyncio.run(download_html(url, settings))
        products = parse_products(html)
        all_products.extend(products)

    print(f"Total products scraped: {len(all_products)}")
    save_catalog(all_products)

if __name__ == "__main__":
    main()