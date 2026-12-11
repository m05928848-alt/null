def find_top_seller(products: dict, sales: dict) -> str:
    revenue = {name: products[name] * sales[name] for name in products}
    return max(revenue, key=revenue.get)


print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))
