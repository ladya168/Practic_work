from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from src.config import settings

engine = create_async_engine(settings.db_url_sqlite)

Session = async_sessionmaker(engine)

class BaseDef(DeclarativeBase):
    pass

class Requests(BaseDef):
    __tablename__ = "requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    request: Mapped[str]
    answer: Mapped[str]
    user_ip: Mapped[int]


async def create_all():
    async with engine.begin() as conn:
        await conn.run_sync(BaseDef.metadata.create_all)

async def drop_all():
    async with engine.begin() as conn:
        await conn.run_sync(BaseDef.metadata.drop_all)

async def get_requests_to_ip(received_ip):
    async with Session() as session:
        query = select(Requests).where(Requests.user_ip == received_ip)
        stmt = await session.execute(query)
        result = stmt.scalars().all()
        return result

async def add_request(request: str, user_ip: str, answer: str):
    async with Session() as session:
        query = Requests(request=request, user_ip=user_ip, answer=answer)
        session.add(query)
        await session.commit()
        return True

