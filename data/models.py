from dataclasses import dataclass, asdict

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

    def to_dict(self):
        return asdict(self)