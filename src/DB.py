from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase

from src.config import settings

engine = create_async_engine(settings.db_url)

Session = async_sessionmaker(engine)

class BaseDef(DeclarativeBase):
    pass

class Requests(BaseDef):
    __tablename__ = "requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    request: Mapped[str]
    user_id: Mapped[int]


class Users(BaseDef):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_ip: Mapped[str]
    username: Mapped[str]
    password: Mapped[str]

async def create_all():
    async with engine.begin() as conn:
        await conn.run_sync(BaseDef.metadata.create_all)

async def drop_all():
    async with engine.begin() as conn:
        await conn.run_sync(BaseDef.metadata.drop_all)

async def get_users_to_ip(received_ip):
    async with Session() as session:
        query = select(Users).where(Users.id == received_ip)
        stmt = await session.execute(query)
        result = stmt.scalar()