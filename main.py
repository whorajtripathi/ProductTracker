from fastapi import  FastAPI,Depends
from module import Product
from fastapi.middleware.cors import CORSMiddleware
from database import session,engine

import database_module

from sqlalchemy.orm import Session 

database_module.Base.metadata.create_all(bind=engine)


app= FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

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


def get_db():
    db=session()
    try:
        yield db 
    finally:    
        db.close()


def init_db():
    db=session()
    count=db.query(database_module.Product).count()

    if count==0:
        for pro in products:
            db.add(database_module.Product(**pro.model_dump()))
        db.commit()

init_db()

@app.get("/home")
def greet():
    return "HIIIIIIIIIIIIIIIIII"


# @app.get("/Products")
# def all_product():
#     return products
@app.get("/products")
def all_product(db:Session=Depends(get_db)):
    db_products=db.query(database_module.Product).all()
    return db_products


@app.get("/products/{id}")
def search_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_module.Product).filter(database_module.Product.id==id).first()
    if db_product:
        return db_product
    return "Product Not Found"

@app.post("/products")
def add_products(pro:Product,db:Session=Depends(get_db)):
    db.add(database_module.Product(**pro.model_dump()))
    db.commit()
    return pro

@app.put("/products/{id}")
def edit_product(id:int,pro:Product,db:Session=Depends(get_db)):
    db_product=db.query(database_module.Product).filter(database_module.Product.id==id).first()
    if db_product:
        db_product.name=pro.name
        db_product.description=pro.description
        db_product.price=pro.price
        db_product.quantity=pro.quantity
        db.commit()
    else:
        return "UnsuccessFull!!"    

@app.delete("/products/{id}")
def delete_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_module.Product).filter(database_module.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return"Deleted Successfully!!"