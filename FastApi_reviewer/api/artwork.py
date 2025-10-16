from datetime import datetime
from typing import Optional
from click import Option
from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from pip._internal.network import session
from pydantic import BaseModel, Field
from FastApi_study.FastApi_reviewer.api.models import *
from FastApi_study.FastApi_reviewer.api.log_and_register import *
from pydantic.v1 import validator
from tortoise.expressions import Q

artwork = APIRouter()


# 艺术作品以及评论的增删改
class BookModel(BaseModel):
    bookName: str
    author: str
    genre: str
    publicationYear: datetime
    ISBN: str


class MovieModel(BaseModel):
    movieTitle: str
    director: str
    releaseYear: datetime
    genre: str
    duration: int


class MusicModel(BaseModel):
    musicTitle: str
    artist: str
    album: str
    releaseYear: datetime
    genre: str


class ContentTypeEnum(str, Enum):
    BOOK = "Book"
    MUSIC = "Music"
    MOVIE = "Movie"


class ReviewModel(BaseModel):
    content_type: ContentTypeEnum
    content_id:int=Field(gt=0)
    rating: int = Field(ge=1, le=5)
    comment: str


    @validator('user_id')
    def validate_user_id(cls, value):
        if value <= 0:
            raise ValueError("用户ID无效")
        return value


@artwork.post('/add_book')
async def add_books(request: Request, b: BookModel, admin_valid: bool = Depends(check_admin)):
    try:
        book_create = await Book.create(
            bookName=b.bookName,
            author=b.author,
            genre=b.genre,
            publicationYear=b.publicationYear,
            ISBN=b.ISBN
        )

        return {"meg": "书籍创建成功！", "info": book_create}

    except Exception as e:
        raise HTTPException(500, f"创建书籍时出错:{str(e)}")


@artwork.post('/add_music')
async def add_musics(request: Request, m: MusicModel, admin_valid: bool = Depends(check_admin)):
    try:
        music_create = await Music.create(
            musicTitle=m.musicTitle,
            artist=m.artist,
            album=m.album,
            releaseYear=m.publicationYear,
            genre=m.genre
        )

        return {"meg": "音乐创建成功", "info": music_create}

    except Exception as e:
        raise HTTPException(500, f"创建音乐时出错{str(e)}")


@artwork.post('/add_movie')
async def add_movies(request: Request, m: MovieModel, admin_valid: bool = Depends(check_admin)):
    try:
        movie_create = await Movie.create(
            movieTitle=m.musicTitle,
            director=m.director,
            releaseYear=m.releaseYear,
            genre=m.genre,
            duration=m.duration
        )

        return {"msg": "创建电影成功", "info": movie_create}

    except Exception as e:
        raise HTTPException(500, f"创建电影时出错：{str(e)}")


@artwork.post('/add_review')
async def add_reviews(
        request: Request,
        r: ReviewModel,
        session_valid: bool = Depends(check_session),
        summary="添加评论"
):
    try:
        user_id=request.session.get("user_id")
        user = await User.get_or_none(userID=user_id)
        review_create = await Review.create(
            user=user,
            contentId=r.content_id,
            contentType=r.content_type,
            rating=r.rating,
            comment=r.comment
        )
        return {"msg": "创建评论成功", "info": review_create}

    except Exception as e:
        raise HTTPException(500, f"创建评论时出错{str(e)}")


@artwork.put('/edit_book')
async def edit_book(request: Request, b: BookModel, admin_valid: bool = Depends(check_admin)):
    try:
        data = b.model_dump(exclude_unset=True)
        book_edit = await Book.filter(bookName=b.bookName).update(**data)

    except Exception as e:
        raise HTTPException(500, f"修改书本信息时出错：:{str(e)}")

    return {"msg": "修改书籍成功！", "info": book_edit}


@artwork.put('/edit_music')
async def edit_music(request: Request, m: MusicModel, admin_valid: bool = Depends(check_admin)):
    try:
        data = m.model_dump(exclude_unset=True)
        music_edit = await Music.filter(movieTitle=m.movieTitle).update(**data)

    except Exception as e:
        raise HTTPException(500, f"修改音乐信息时出错：{str(e)}")

    return {"msg": "修改音乐成功！", "info": music_edit}


@artwork.put('/edit_movie')
async def edit_movie(request: Request, m: MovieModel, admin_valid: bool = Depends(check_admin)):
    try:
        data = m.model_dump(exclude_unset=True)
        movie_edit = await Movie.filter(movieTitle=m.movieTitle).update(**data)

    except Exception as e:
        raise HTTPException(500, f"修改电影信息时出错:{str(e)}")

    return {"msg": "修改电影成功！", "info": movie_edit}


@artwork.delete('/delete_book')
async def delete_book(request: Request, bookname: str, admin_valid: bool = Depends(check_admin)):
    try:
        delete_book = await Book.filter(bookName=bookname).delete()

    except Exception as e:
        raise HTTPException(500, f"删除书本时出错:{str(e)}")

    return {"msg": "删除成功！"}


@artwork.delete('/delete_movie')
async def delete_movie(request: Request, movietitle: str, admin_valid: bool = Depends(check_admin)):
    try:
        delete_movie = await Movie.filter(movieTitle=movietitle).delete()

    except Exception as e:
        raise HTTPException(500, f"删除电影时出错了:{str(e)}")

    return {"msg": "删除成功！"}


@artwork.delete('/delete_music')
async def delete_music(request: Request, musictitle: str, admin_valid: bool = Depends(check_admin)):
    try:
        delete_music = await Music.filter(duration=musictitle).delete()

    except Exception as e:
        raise HTTPException(500, f"删除音乐时出错了:{str(e)}")

    return {"msg": "删除成功"}
