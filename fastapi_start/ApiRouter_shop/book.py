from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Union, Optional,List

book = APIRouter()


class bookinfo(BaseModel):
    #继承BaseModel,会被解释为请求体参数
    BookID: int = 0000
    Title: str
    Author: str
    ISBN: int
    price: float = Field(default=114.5, gt=0.00, lt=1000.00)  #用Field指定数据的默认值，区间
    description: Union[str, None] = None #使用Union指定数据类型


@book.post('/bookinfo')  # get是没有请求体的，只有post才有，别写错了
async def read_book(BookInfo: bookinfo):
    return BookInfo
