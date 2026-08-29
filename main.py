from fastapi import FastAPI, Request
from mockData import products

app = FastAPI()


@app.get("/")
def Home():
    return "Welcome to fastapi series"


@app.get("/contact")
def contact():
    return "please contact us anytime."


@app.get("/products")
def get_products():
    return products


## Path Params =>


@app.get("/product/{product_id}")
def get_one_product(product_id: int):
    for oneProduct in products:
        if oneProduct.get("id") == product_id:
            return oneProduct

    return {"error": "Product is not found with this id"}


## Query Params =>


@app.get("/greet")
def greet_User(request : Request):
    query_params = dict(request.query_params)
    return {"greet" : f"Hello {query_params.get("name")}, how are you and age is {query_params.get("age")}?"}
