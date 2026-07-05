from fastapi import  FastAPI
from module import Product

from database import session,engine

import database_module

database_module.Base.metadata.create_all(bind=engine)



app= FastAPI();

products = [
    Product(id=1, name="Mobile", description="Smart Phone", price=12000, quantity=1),
    Product(id=2, name="Laptop", description="Gaming Laptop", price=85000, quantity=1),
    Product(id=3, name="Headphones", description="Wireless Bluetooth Headphones", price=3500, quantity=1),
    Product(id=4, name="Smartwatch", description="Fitness Smart Watch", price=4999, quantity=1),
    Product(id=5, name="Tablet", description="Android Tablet", price=18000, quantity=1),
    Product(id=6, name="Camera", description="DSLR Camera", price=65000, quantity=1),
    Product(id=7, name="Keyboard", description="Mechanical Keyboard", price=2800, quantity=1),
    Product(id=8, name="Mouse", description="Wireless Optical Mouse", price=1200, quantity=1),
    Product(id=9, name="Monitor", description="24-inch Full HD Monitor", price=14500, quantity=1),
    Product(id=10, name="Printer", description="All-in-One Inkjet Printer", price=9500, quantity=1)
]

@app.get("/home")
def greet():
    return "HIIIIIIIIIIIIIIIIII"


# @app.get("/Products")
# def all_product():
#     return products
@app.get("/Products")
def all_product():
    db=session()


@app.get("/Products/{id}")
def search_product(id:int):
    for pro in products:
        if pro.id==id:
            return pro
    return "Product Not Found"

@app.post("/Products")
def add_products(pro:Product):
    products.append(pro)
    return products

@app.put("/Products/{id}")
def edit_product(id:int,pro:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=pro
            return "Updated successfully!!"

    return "UnsuccessFull!!"    

@app.delete("/Products/{id}")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[id-1]
            return"Deleted Successfully!!"