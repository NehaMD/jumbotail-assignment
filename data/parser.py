from bs4 import BeautifulSoup
import random
from models import Product
from utils import *

def parse_products(html):
    soup = BeautifulSoup(html, "html.parser")
    items = soup.select("div[data-component-type='s-search-result']")

    products = []

    for item in items:
        title_tag = item.h2
        if not title_tag:
            continue

        title = title_tag.text.strip()

        product = Product(
            product_id=str(hash(title)),
            title=title,
            brand=detect_brand(title),
            category="electronics",
            price=extract_price(item.text),
            rating=random.uniform(3.0, 5.0),
            num_reviews=random.randint(50, 20000),
            units_sold=random.randint(100, 100000),
            stock_available=random.choice([True, True, True, False]),
            color=extract_color(title),
            storage_gb=extract_storage(title),
            ram_gb=extract_ram(title),
            description=title
        )

        products.append(product)

    return products