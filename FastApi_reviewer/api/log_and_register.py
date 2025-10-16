from fastapi import APIRouter,Depends, HTTPException,Response,Request,HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from FastApi_study.FastApi_reviewer.api.models import *
from starlette.middleware.sessions import SessionMiddleware
from starlette.status import HTTP_403_FORBIDDEN
from passlib.context import CryptContext

account = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserCreate(BaseModel):
    username: str
    password: str
    email: str

class LoginRequest(BaseModel):
    username: str
    password: str


async def check_session(request: Request):
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(403,"请登录！")  # 直接返回重定向

    user = await User.get_or_none(userID=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    return True



async def check_admin(id=Depends(check_session)):
    user_id = id
    user = await User.get_or_none(userID=user_id)
    if not user.is_admin:# 假设is_admin是布尔字段
        raise HTTPException(
            status_code=HTTP_403_FORBIDDEN,
            detail="需要管理员权限"
        )

    return True


@account.post('/register')
async def register(u: UserCreate):
    if await User.exists(userName=u.username):
        raise HTTPException(status_code=400, detail="用户名已存在")

    user = await User.create(
        userName=u.username,
        passwordHash=pwd_context.hash(u.password),  # 哈希存储
        email=u.email

    )
    return {"msg": "注册成功", "user": user.userName}


@account.post('/login')
async def login(request:Request,log: LoginRequest):
    user = await User.get_or_none(userName=log.username)
    if not user or not pwd_context.verify(log.password, user.passwordHash):
        raise HTTPException(status_code=400, detail="用户名或密码错误")

    request.session['user_id'] = user.userID

    if user.is_admin == 1:
        return {"msg":"欢迎您，尊敬的管理员！"}

    return {"msg": "登录成功"}

@account.get('/logout')
async def logout(request:Request,session_valid:bool=Depends(check_session)):
    request.session.clear()
    return{
        "msg":"登出成功！"
    }


