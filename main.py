from ast import Delete
from fastapi import FastAPI
from models import product

app = FastAPI()


@app.get("/")
def greet():
    return "hello bitch i am working fine"

products = [
    product(id=1, 
    name="Smartphone", 
    price=499.99, 
    description="Latest Android smartphone with AMOLED display", 
    quantity=15),

product(id=2, 
    name="Laptop", 
    price=899.50, 
    description="Lightweight laptop with 16GB RAM and 512GB SSD", 
    quantity=8),

product(id=3, 
    name="Wireless Earbuds", 
    price=79.99, 
    description="Noise-cancelling wireless earbuds with charging case", 
    quantity=25),

product(id=4, 
    name="Smartwatch", 
    price=199.00, 
    description="Fitness tracking smartwatch with heart rate monitor", 
    quantity=30),

product(id=5, 
    name="Mechanical Keyboard", 
    price=120.75, 
    description="RGB mechanical keyboard with blue switches", 
    quantity=12),

product(id=6, 
    name="Gaming Mouse", 
    price=59.49, 
    description="High precision gaming mouse with customizable buttons", 
    quantity=40)

]

@app.get("/products")
def get_products():
    return products

@app.get("/products/{id}")
def getproduct_by_id(id:int):
    for product in products:
        if product.id == id:
            return product

    return "product not found"

@app.post("/products")
def add_Product_by_id(product:product):
    products.append(product)
    return product

@app.delete("/products")
def del_product(id: int):
    for index, item in enumerate(products):
        if item.id == id:
            del products[index]
            return {"message": "Product deleted"}
    return {"error": "Product not found"}
