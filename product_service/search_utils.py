from typing import List, Dict
from .db import products_db

def rank_products(products: List[Dict], query: str) -> List[Dict]:
    query_lower = query.lower()

    def score(product):
        title = product["title"].lower()
        desc = product["description"].lower()
        score = 0

        # 1. Keyword match in title (+10 points per match)
        if query_lower in title:
            score += 10
        # 2. Keyword match in description (+5 points)
        if query_lower in desc:
            score += 5
        # 3. Stock available (+5 points)
        if product["stock"]:
            score += 5
        # 4. Rating weight
        score += product.get("rating", 0)
        # 5. Units sold weight
        score += product.get("metadata", {}).get("units_sold", 0) / 100

        return score

    ranked = sorted(products, key=score, reverse=True)
    return ranked

def search_products(query: str):
    # Convert Product objects to dict
    products_list = [p.to_dict() for p in products_db.values()]
    return rank_products(products_list, query)