from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database.connection import get_db
from repositories.notif_repo import NotificationRepository
from services.notif_service import NotificationService

async def get_notification_service(db: AsyncSession = Depends(get_db)) -> NotificationService:
    repo = NotificationRepository(db)
    return NotificationService(repo)

async def get_current_user():
    # Мокаем юзера (например, менеджер компании)
    return {"id": 1, "role": "Manager"}