from fastapi import FastAPI, Query
from typing import Annotated
from pydantic import BaseModel 

from database import engine, SessionLocal
from models import Category, Base
# app = FastAPI(title="My first api")


# class ProductApi(BaseModel):
# 	product_name: str
# 	quantity: int 
# 	price: float 


# class BookApi(BaseModel): 
# 	title: str
# 	author: str
# 	price: int
 

# class Library(BaseModel): 
# 	title: str
# 	pages: int
# 	author:str

# @app.get(path='/students/{student_id}')
# async def get_student(student_id: int, course: str, year:int) :
# 	return {
# 		"student_id": student_id, 
# 		"course": course, 
# 		"year": year,
# 		"message": f"Student {student_id} is enrolled to  {course} in {year}"
# 	}


# @app.post(path='/orders/{order_id}')
# async def post_orders(order_id, data: ProductApi):
# 	total = data.quantity * data.price 
# 	return {
# 		"order_id": order_id,
# 		"product_name": data.product_name,
# 		"quantity": data.quantity, 
# 		"price" : data.price,
# 		"message": f"Total: {total} for {order_id}"
# 	}


# @app.post(path='/books/')
# async def getbook_discount(book: BookApi, discount: float = Query(0, ge=0, le=100)):
# 	discount_amount = book.price * (discount / 100)
# 	total_price = book.price - discount_amount 
# 	return { 
# 		"title": book.title,
# 		"author": book.author,
# 		"price": book.price, 
# 		"entered_discount": discount_amount,
# 		"discount_price": total_price
# 	}


# @app.post(path='/library/{book_id}')
# async def get_book_by(book_id:int, library:Library, lang: str= None, year:int=None):
# 	return {
# 		"title": library.title,
# 		"author": library.author, 
# 		"pages": library.pages
# 	}


#  With SqlAlchemy 
Base.metadata.create_all(bind=engine)

db = SessionLocal()

categories = db.query(Category).all()