from models import Product
from .crud import add_product

sample_products = [
    Product("101", "Iphone 17", "Apple", "Mobile", 81999, 4.2, 120, 500, True, "Black", 128, 8,
            "6.3-inch 120Hz ProMotion OLED display with 3,000 nits peak brightness, powered by the A19 chip."),
    Product("102", "Iphone 16", "Apple", "Mobile", 77999, 4.0, 80, 300, True, "Blue", 128, 6,
            "This is the iphone 16 128GB black color"),
]

for p in sample_products:
    add_product(p)