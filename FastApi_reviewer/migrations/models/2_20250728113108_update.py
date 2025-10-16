from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `book` RENAME COLUMN `bookId` TO `bookID`;
        ALTER TABLE `movie` RENAME COLUMN `movieId` TO `movieID`;
        ALTER TABLE `music` RENAME COLUMN `musicId` TO `musicID`;
        CREATE TABLE IF NOT EXISTS `reviews` (
    `reviewId` INT NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT '评论ID',
    `contentType` VARCHAR(5) NOT NULL COMMENT '内容类型',
    `contentId` INT NOT NULL COMMENT '内容ID',
    `rating` INT NOT NULL COMMENT '打分(1-5分)',
    `comment` LONGTEXT,
    `createdAt` DATETIME(6) NOT NULL COMMENT '评论创建时间' DEFAULT CURRENT_TIMESTAMP(6),
    `user_id` INT NOT NULL COMMENT '关联用户ID',
    CONSTRAINT `fk_reviews_user_ec3fe744` FOREIGN KEY (`user_id`) REFERENCES `user` (`userID`) ON DELETE CASCADE
) CHARACTER SET utf8mb4;
        ALTER TABLE `user` RENAME COLUMN `userId` TO `userID`;
        DROP TABLE IF EXISTS `reviews`;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `book` RENAME COLUMN `bookID` TO `bookId`;
        ALTER TABLE `user` RENAME COLUMN `userID` TO `userId`;
        ALTER TABLE `movie` RENAME COLUMN `movieID` TO `movieId`;
        ALTER TABLE `music` RENAME COLUMN `musicID` TO `musicId`;
        DROP TABLE IF EXISTS `reviews`;"""
