from fastapi import FastAPI, Depends, HTTPException
import uvicorn
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.requests import Request
from tortoise.contrib.fastapi import register_tortoise
import secrets
from api.log_and_register import account, check_session
from settings import TORTOISE_ORM
from api.data_select import Data
from api.artwork import artwork
from starlette.middleware.base import BaseHTTPMiddleware
app = FastAPI()



# ORM配置
register_tortoise(
    app,
    config=TORTOISE_ORM,
    generate_schemas=True,  # 在第一次运行时生成表结构，生产环境建议关闭
)



# 1. 添加 CORS 中间件（全局生效）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源
    allow_credentials=True,  # 允许携带 Cookie
    allow_methods=["*"],  # 允许所有 HTTP 方法
    allow_headers=["*"],  # 允许所有 Header
)

# 2. 添加 Session 中间件（全局生效）
app.add_middleware(
    SessionMiddleware,
    secret_key=secrets.token_urlsafe(32),  # 随机密钥
    session_cookie="session_id",  # Cookie 名称
    max_age=3600,  # 过期时间（秒）
    https_only=False,  # 生产环境建议 True
)


#app.include_router(Book, prefix='/Book', tags=["书籍"])
app.include_router(account, prefix='/account', tags=["登陆和注册"])
app.include_router(Data, prefix='/data', tags=['数据查询'])
app.include_router(artwork, prefix='/artwork',tags=['作品和评论的增删改'])






@app.get('/index')
async def index(request: Request):
    user_id = request.session.get('user_id')
    if not user_id:
        raise HTTPException(403,"请登录！")

    return {"message": "欢迎来到首页！"}



if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)
