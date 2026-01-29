from .models import Product
from typing import Dict

# In-memory storage for products
products_db: Dict[int, Product] = {}
current_product_id = 100  # starting ID