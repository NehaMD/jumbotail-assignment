from dataclasses import dataclass, asdict
from typing import Dict

@dataclass
class Product:
    product_id: str
    title: str
    brand: str
    category: str
    price: float
    rating: float
    num_reviews: int
    units_sold: int
    stock_available: bool
    color: str
    storage_gb: int
    ram_gb: int
    description: str
    metadata: Dict[str, str] = None

    def to_dict(self):
        return {
            "productId": int(self.product_id),
            "title": self.title,
            "description": self.description,
            "rating": self.rating,
            "stock": 1 if self.stock_available else 0,
            "price": self.price,
            "mrp": self.price,
            "currency": "Rupee",
            "metadata": self.metadata or {
                "brand": self.brand,
                "category": self.category,
                "color": self.color,
                "ram": f"{self.ram_gb}GB",
                "storage": f"{self.storage_gb}GB",
                "num_reviews": str(self.num_reviews),
                "units_sold": str(self.units_sold)
            }
        }