from fastapi import APIRouter
from pydantic import BaseModel

users = APIRouter()

@users.get("/login")
async def login():
    return {"message":"login"}

@users.get("/reg")
async def reg():
    return {"message":"reg"}

#请求体数据，自己补充，实现
#1.引用BASEMODEL进行数据校验
#2.声明一个数据体作为查询参数
#3.数据的是否必填？涉及默认值。数据校验，要求数据的类型、取值等等要求
#4.validate结合断言数据校验
#5.数据体嵌套
