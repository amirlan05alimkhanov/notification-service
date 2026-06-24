from fastapi import FastAPI
from contextlib import asynccontextmanager
from api.routers.notifications import router as notifications_router
from database.connection import engine, Base
from models.notification import Notification

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("\n[LIFESPAN] Запуск Notification Service. Проверка базы данных...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("[LIFESPAN] Таблицы уведомлений успешно инициализированы!\n")
    yield

app = FastAPI(title="Modular Payouts - Notification Service", lifespan=lifespan)

app.include_router(notifications_router)