from fastapi import APIRouter


shop = APIRouter()

@shop.get('/food/{name}')
async def food(name,price=None):
    return {"message":"food shop","name":name,"price":price}

@shop.get('/sport')
async def food():
    return {"message":"sport shop"}