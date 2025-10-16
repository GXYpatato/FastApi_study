from fastapi import APIRouter
from pydantic import BaseModel
from FastApi_study.FastApi_reviewer.api.models import *
from datetime import datetime

BOOK = APIRouter()


class BookModule(BaseModel):
    name: str
    author: str
    genre: str
    publication_Year: datetime
    isbn: str


# 查询：get、all、filter 过滤查询用深度查询:.value("column")
@BOOK.get('/getbook/{b_id}')
async def getbook(b_id):
    # book = await Book.all()  #这里的Book是models文件里的数据，跟ORM联系上了
    # book = await Book.get(book_id=b_id)
    book = await Book.filter(book_id=b_id).values("author")
    # 过滤查询可以用fliter，比如.fliter(id_in=[1,2,3,4,5])/(id_gt=200)/(id__range=[1,200])
    # 数据查询一般就大于小于等于，存在，范围：gt,lt,=,in.range
    return book

    # 多对多查询


# 增加：实例化后，column对其后，save，别把column写错了
# 不用实例化，直接<Module_name>.craet(column对其),返回实例化bookk
@BOOK.post('/addbook')
async def addbook(b: BookModule):
    # bookk = Book(book_id=b.book_id,book_name=b.name, author=b.author)
    # await bookk.save()

    bookk = await Book.create(book_id=b.book_id, book_name=b.name, author=b.author)

    return bookk

    # 一对多关系：比如我现在学生要选课，一门课有多个学生，用上面的简单的create添加学生信息后，课程这个表里的学生并
    # 不会更新，需要用新的添加方式
    # choose_course = await Course.fliter(stu_id__in=stu.courses)  这里的stu是学生表，stu.course是stu的数据
    # fliter返回的是一个列表对象，需要*打散再增加数据

    # await students.course.add(*choose_course)
    # 这里的students.course就是接口文件的models实例对象


@BOOK.put('/updatebook')
async def updatebook():
    return {
        "操作": "修改一个学生"
    }
