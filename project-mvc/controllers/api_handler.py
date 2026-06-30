users = [
    {
        "id": 101,
        "name": "Produk A"
    },
    {
        "id": 102,
        "name": "Produk B"
    }
]

def get_products():
    return {
        "status": "success",
        "data": users
    }