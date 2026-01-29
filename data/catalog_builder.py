import json
from models import Product

def save_catalog(products, path="products.json"):
    from pathlib import Path
    file_path = Path(path)
    # create parent folder if needed
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        import json
        json.dump([p.to_dict() for p in products], f, indent=2)