import re
import random

def extract_price(text):
    match = re.search(r'₹([\d,]+)', text)
    return float(match.group(1).replace(',', '')) if match else random.randint(30000, 90000)

def extract_storage(title):
    match = re.search(r'(\d+)\s?GB', title)
    return int(match.group(1)) if match else random.choice([64, 128, 256])

def extract_ram(title):
    match = re.search(r'(\d+)\s?GB RAM', title)
    return int(match.group(1)) if match else random.choice([4, 6, 8])

def extract_color(title):
    colors = ["red", "black", "blue", "white", "green"]
    for c in colors:
        if c in title.lower():
            return c
    return "unknown"

def detect_brand(title):
    brands = ["iphone", "samsung", "redmi", "oneplus"]
    for b in brands:
        if b in title.lower():
            return b
    return "unknown"