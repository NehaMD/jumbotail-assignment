from fastapi import FastAPI, HTTPException, Query
from typing import Dict

# Relative imports for your package
from .models import Product
from .crud import add_product, update_metadata, search_products

import json
from pathlib import Path

app = FastAPI(title="Product Microservice")

# Load sample data on startup
@app.on_event("startup")
def load_sample_data():
    # Compute absolute path to data/products.json
    base_dir = Path(__file__).parent.parent  # D:\Jumbotail
    json_file = base_dir / "data" / "products.json"

    if json_file.exists():
        with open(json_file, "r", encoding="utf-8") as f:
            products_list = json.load(f)

        # Add products to in-memory DB
        for p_data in products_list:
            product = Product(**p_data)
            add_product(product)
        print(f"Loaded {len(products_list)} products into memory")
    else:
        print(f"products.json not found at {json_file}")

# Root endpoint
@app.get("/")
def root():
    return {"status": "server running"}

# 1. Add Product
@app.post("/api/v1/product")
def api_add_product(product: Product):
    product_id = add_product(product)
    return {"productId": product_id}

# 2. Update Metadata
@app.put("/api/v1/product/meta-data")
def api_update_metadata(productId: int, metadata: Dict[str, str]):
    updated_product = update_metadata(productId, metadata)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"productId": updated_product.product_id, "metadata": updated_product.metadata}

# 3. Search Products
@app.get("/api/v1/search/product")
def api_search_product(query: str = Query(..., min_length=1)):
    results = search_products(query)
    return {"data": results}