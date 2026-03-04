from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Modèle de données
class Product(BaseModel):
    id: int
    name: str
    price: float

products = []

@app.get("/")
def home():
    return {"message": "Bienvenue sur FastAPI"}

@app.get("/products")
def get_products():
    return products

@app.post("/products")
def create_product(product: Product):
    products.append(product)
    return product