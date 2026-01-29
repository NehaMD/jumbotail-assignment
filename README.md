# Product Microservice

A FastAPI microservice to store, update, and search products. Loads products from `data/products.json` and keeps them in-memory.

---

## Requirements

- Python 3.11+
- FastAPI & Uvicorn

```bash
pip install fastapi uvicorn

cd D:\Jumbotail
python -m uvicorn product_service.main:app --reload

```