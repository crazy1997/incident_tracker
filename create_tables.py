import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from app.infrastructure.models import Base
from app.core.config import settings

async def init_db():
    engine = create_async_engine(settings.DATABASE_URL, echo=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(init_db())