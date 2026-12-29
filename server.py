from fastapi import Body,FastAPI,Path
from pydantic import BaseModel,Field
from typing import Optional

app = FastAPI()

BOOKS = []

class Book:
    def __init__(self,id,name):
        self.id:int = id
        self.name:str = name


class BookRequest(BaseModel):
    id:Optional[int] = None
    name:str = Field(min_length=3, max_length=50)


BOOKS.append(Book(1,"hp1"))
BOOKS.append(Book(2,"hp5"))
BOOKS.append(Book(3,"hp9"))
BOOKS.append(Book(4,"hp10"))

        

@app.get("/books")
async def get_books():
    return BOOKS


@app.get("/books/{book_id}")
async def get_book_by_id(book_id:int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book

@app.post("/create_book")
async def create_book(book_request:BookRequest):
    new_book = Book(**book_request.model_dump())
    print(new_book)
    BOOKS.append(new_book)


































# orders = [{}]

# @app.get("/api/{id}")
# async def first(id:int):
#     return {"message":"hellow", "id":id}

# @app.get("/api")
# async def second(query:str):
#     return {"message":"bye","name":query}


# @app.post("order")
# async def add_order(order_body = Body()):
#     orders.append(order_body)
#     return orders

# @app.get("/order/{id}")
# async def get_order_by_id(id:int):
#     for order in orders:
#         if order.get("id") == id:
#             return order
#     return {"message":"Not Found"}


