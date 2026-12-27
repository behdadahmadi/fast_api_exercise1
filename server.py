from fastapi import Body,FastAPI

app = FastAPI()

orders = [{}]

@app.get("/api/{id}")
async def first(id:int):
    return {"message":"hellow", "id":id}

@app.get("/api")
async def second(query:str):
    return {"message":"bye","name":query}


@app.post("order")
async def add_order(order_body = Body()):
    orders.append(order_body)
    return orders

@app.get("/order/{id}")
async def get_order_by_id(id:int):
    for order in orders:
        if order.get("id") == id:
            return order
    return {"message":"Not Found"}


