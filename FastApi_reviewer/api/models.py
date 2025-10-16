from tortoise.models import Model
from tortoise import fields
from enum import Enum

class User(Model):
    userID = fields.IntField(pk=True, description='用户ID', null=False)
    userName = fields.CharField(max_length=12, description='用户名', NULL=False)
    passwordHash = fields.CharField(max_length=255, description='密码的哈希值', NULL=False)
    email = fields.CharField(max_length=25, description='用户邮箱', NULL=True)
    is_admin = fields.BooleanField(description='管理员权限', default=False, null=False)


class Movie(Model):
    movieID = fields.IntField(pk=True, description="电影ID")
    movieTitle = fields.CharField(max_length=255, description="电影标题", null=False)
    director = fields.CharField(max_length=100, description="导演", null=True)
    releaseYear = fields.DateField(description="上映时间", null=True)
    genre = fields.CharField(max_length=50, description="电影类型", null=True)
    duration = fields.IntField(description="电影时长（分钟）", null=True)

    # 一对多关系(选课系统示范)
    # clas = fields.ForeignKeyField("modles.clas", related_name='clas')
    #                               关联的表            关联的元素S
    # 多对多
    # course = fields.ManyToManyField("modles.course", related_name='course')


class Book(Model):
    bookID = fields.IntField(pk=True, description="书籍ID", null=False)
    bookName = fields.CharField(max_length=20, description="书籍名称", null=False)
    author = fields.CharField(max_length=30, description="书籍作者", null=False)
    genre = fields.CharField(max_length=50, description="书籍分类", null=True)
    publicationYear = fields.DateField(description="出版时间", null=True)
    ISBN = fields.CharField(max_length=13, description="ISBN", null=True)


class Music(Model):
    musicID = fields.IntField(pk=True, description="书籍ID", null=False)
    musicTitle = fields.CharField(max_length=255, description="音乐名", null=False)
    artist = fields.CharField(max_length=100, description="音乐家", null=False)
    album = fields.CharField(max_length=255, description='所属专辑', null=True)
    releaseYear = fields.DateField(description='发布时间', null=True)
    genre = fields.CharField(max_length=50, description='音乐流派', null=True)





class ContentTypeEnum(str, Enum):
    BOOK = "Book"
    MUSIC = "Music"
    MOVIE = "Movie"


class Review(Model):
    reviewId = fields.IntField(pk=True, description="评论ID")

    user = fields.ForeignKeyField(
        "models.User",
        related_name="reviews",
        on_delete=fields.CASCADE,
        description="关联用户ID"
    )

    contentType = fields.CharEnumField(
        ContentTypeEnum,
        description="内容类型"
    )

    contentId = fields.IntField(description="内容ID", null=False)

    rating = fields.IntField(
        description='打分(1-5分)',
        max=5,
        min=1,
        null=False
    )

    comment = fields.TextField(max_length=1000, null=True)

    createdAt = fields.DatetimeField(
        auto_now_add=True,
        description="评论创建时间"
    )

    class Meta:
        table = "reviews"