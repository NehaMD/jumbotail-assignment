from .db import products_db, current_product_id
from .models import Product
from typing import Dict, List
from .search_utils import rank_products

def add_product(product: Product) -> int:
    global current_product_id
    current_product_id += 1
    product.product_id = str(current_product_id)
    # Initialize metadata if not already
    if product.metadata is None:
        product.metadata = {
            "brand": product.brand,
            "category": product.category,
            "color": product.color,
            "ram": f"{product.ram_gb}GB",
            "storage": f"{product.storage_gb}GB",
            "num_reviews": str(product.num_reviews),
            "units_sold": str(product.units_sold)
        }
    products_db[current_product_id] = product
    return current_product_id

def update_metadata(product_id: int, metadata: Dict[str, str]):
    if product_id not in products_db:
        return None
    # Merge existing metadata with new metadata
    if products_db[product_id].metadata is None:
        products_db[product_id].metadata = {}
    products_db[product_id].metadata.update(metadata)
    return products_db[product_id]

def search_products(query: str) -> List[Dict]:
    # Returns list of product dictionaries ranked
    products = list(products_db.values())
    ranked_products = rank_products(query, products)
    return [p.to_dict() for p in ranked_products]