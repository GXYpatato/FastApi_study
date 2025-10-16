from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from FastApi_study.FastApi_reviewer.api.log_and_register import check_session
from FastApi_study.FastApi_reviewer.api.models import *
from pydantic import BaseModel
from tortoise.exceptions import DoesNotExist

Data = APIRouter()


class ResponseModel(BaseModel):
    book: list
    movie: list
    music: list

class Content_Type(str, Enum):
    Book = "Book"
    Movie = "Movie"
    Music = "Music"

@Data.get("/", response_model=ResponseModel)
async def get_data(session_valid = Depends(check_session)):
    try:
        books = await Book.all().values()
        movies = await Movie.all().values()
        musics = await Music.all().values()

        return {"book": books, "movie": movies, "music": musics}

    except DoesNotExist:
        raise HTTPException(404, "data not found")
    except Exception as e:
        raise HTTPException(500, f"Database error: {str(e)}")


#多路径查询
@Data.get("/reviews")
@Data.get("/reviews/{content_type}")
@Data.get("/reviews/{content_type}/{content_id}")
async def get_reviews(
        content_type:Optional[Content_Type]=None,
        content_id:Optional[int]=None
):
    #检查ContentType
    if content_type and content_type not in Content_Type:
        raise HTTPException(400, "content type not supported")

    #构建查询，返回一个字典
    query={}
    if content_type:
        query["content_type"] = content_type.value
    if content_id is not None:
        query["content_id"] = content_id

     #try和except配合使用
    try:
        if not query:
            reviews = await Review.all()
        else:
            reviews = await Review.filter(**query)

    except Exception as e:
        raise HTTPException(500, f"Database error: {str(e)}")

