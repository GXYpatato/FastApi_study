from fastapi import FastAPI
import uvicorn
from app01.shop import shop
from app02.users import users
from book import book
app = FastAPI()

app.include_router(shop,prefix='/shop',tags=["购物中心接口"])
app.include_router(users,prefix='/users',tags=["用户中心接口"])
app.include_router(book,prefix='/book',tags=["书籍信息"])


if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)