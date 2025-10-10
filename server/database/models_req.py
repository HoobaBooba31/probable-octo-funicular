from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import asyncio
from models import Base, User, AIModel
from dotenv import load_dotenv
from sqlalchemy import inspect

engine = create_async_engine(f'postgresql+psycopg2://postgres:123@{"HOST_NAME"}:5432/AI_IN_TG_DB')

async def init_db():
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    if not tables:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("Database initialized.")
        return 1
    else:
        return 0
    # Create a session factory


async def add_user(telegram_id: int):
    async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
    async with async_session() as session:
        user = User(telegram_id=telegram_id)
        session.add(user)
        session.commit()


async def add_model(model: str,
                    API_key: str, 
                    URL_send: str, 
                    model_name: str, 
                    type_of_model: str, 
                    tokens: int = 0, 
                    is_free_usage: bool = False,
                    additional_payload: dict = {}, 
                    additional_params: dict = {}):
    async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
    try:
        async with async_session() as session:
            ai_model = AIModel(
                model=model,
                API_key=API_key,
                URL_send=URL_send,
                model_name=model_name,
                tokens=tokens,
                type_of_model=type_of_model,
                is_free_usage=is_free_usage,
                additional_payload=additional_payload,
                additional_params=additional_params
            )
            session.add(ai_model)
            session.commit()
            return 1
    except Exception as e:
        print(f"Error adding model: {e}")
        return 0

async def remove_model(model_name: str):
    async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
    async with async_session() as session:
        result = await session.execute(
            f"DELETE FROM ai_models WHERE model_name = :model_name",
            {"model_name": model_name}
        )
        await session.commit()
        return result.rowcount