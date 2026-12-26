from fastapi import Body,FastAPI

app = FastAPI()

@app.get("/api")
async def first():
    return "Hellow"