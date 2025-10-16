import aiomysql
import asyncio
import pytest

# 使用 pytest-asyncio 的 fixture 来支持 async def 测试函数
@pytest.mark.asyncio
async def test_connection():
    pool = await aiomysql.create_pool(
        host='127.0.0.1',
        port=3306,
        user='root',
        password='gxy040720',
        db='fastapi_reviewer'
    )
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT 1")
            result = await cur.fetchone()
            assert result == (1,)