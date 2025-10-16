from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `book` (
    `bookId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '书籍id',
    `bookName` VARCHAR(20) NOT NULL COMMENT '书籍名称',
    `author` VARCHAR(30) NOT NULL COMMENT '书籍作者',
    `genre` VARCHAR(50) COMMENT '书籍分类',
    `publicationYear` DATE COMMENT '出版时间',
    `ISBN` VARCHAR(13) COMMENT 'ISBN'
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `movie` (
    `movieId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '电影id',
    `movieTitle` VARCHAR(255) NOT NULL COMMENT '电影标题',
    `director` VARCHAR(100) COMMENT '导演',
    `releaseYear` DATE COMMENT '上映时间',
    `genre` VARCHAR(50) COMMENT '电影类型',
    `duration` INT COMMENT '电影时长（分钟）'
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `music` (
    `musicId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '书籍id',
    `musicTitle` VARCHAR(255) NOT NULL COMMENT '音乐名',
    `artist` VARCHAR(100) NOT NULL COMMENT '音乐家',
    `album` VARCHAR(255) COMMENT '所属专辑',
    `releaseYear` DATE COMMENT '发布时间',
    `genre` VARCHAR(50) COMMENT '音乐流派'
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `user` (
    `userId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '用户id',
    `userName` VARCHAR(12) NOT NULL COMMENT '用户名',
    `passwordHash` VARCHAR(255) NOT NULL COMMENT '密码的哈希值',
    `email` VARCHAR(25) NOT NULL COMMENT '用户邮箱',
    `is_admin` BOOL NOT NULL COMMENT '管理员权限' DEFAULT 0
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `reviews` (
    `reviewId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '评论ID',
    `contentType` VARCHAR(10) NOT NULL COMMENT '分类（书籍，音乐，电影三者其一）',
    `contentId` INT NOT NULL COMMENT '分类id' DEFAULT 1,
    `rating` INT NOT NULL COMMENT '打分(1-5分)',
    `comment` VARCHAR(1000) NOT NULL,
    `creatAt` DATE NOT NULL COMMENT '评论创建时间',
    `user_id_id` INT NOT NULL COMMENT '关联用户id',
    CONSTRAINT `fk_reviews_user_5f9d829f` FOREIGN KEY (`user_id_id`) REFERENCES `user` (`userId`) ON DELETE CASCADE
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `aerich` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `version` VARCHAR(255) NOT NULL,
    `app` VARCHAR(100) NOT NULL,
    `content` JSON NOT NULL
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """
