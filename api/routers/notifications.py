from fastapi import APIRouter, Depends, status
from typing import List
from schemas.notification import NotificationCreate, NotificationResponse
from services.notif_service import NotificationService
from api.dependencies import get_notification_service, get_current_user

router = APIRouter(prefix="/api/v1/notifications", tags=["Notifications"])

@router.post("/send", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
async def send_notification(
    payload: NotificationCreate,
    service: NotificationService = Depends(get_notification_service)
):
    """Эндпоинт для вызова из других микросервисов (системный метод)"""
    notification = await service.send_and_log_notification(payload)
    return NotificationResponse.model_validate(notification)

@router.get("", response_model=List[NotificationResponse])
async def get_my_notifications(
    user: dict = Depends(get_current_user),
    service: NotificationService = Depends(get_notification_service)
):
    """Эндпоинт для самого пользователя, чтобы посмотреть свою историю"""
    notifications = await service.get_user_notifications(user["id"])
    return [NotificationResponse.model_validate(n) for n in notifications]