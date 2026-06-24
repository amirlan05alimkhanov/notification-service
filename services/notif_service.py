import logging
from repositories.notif_repo import NotificationRepository
from models.notification import Notification
from schemas.notification import NotificationCreate

logger = logging.getLogger("uvicorn.error")


class NotificationService:
    def __init__(self, repo: NotificationRepository):
        self.repo = repo

    async def send_and_log_notification(self, payload: NotificationCreate) -> Notification:
        # 1. Сохраняем уведомление во внутреннюю БД микросервиса
        new_notification = Notification(**payload.model_dump())
        saved_notification = await self.repo.create(new_notification)

        # 2. Имитируем интеграцию с внешними шлюзами (Email / Telegram) в консоли uvicorn
        logger.info("\n" + "🔔" * 20)
        logger.info(f"[NOTIFICATION CENTER] Отправка внешнего уведомления!")
        logger.info(f"Кому (User ID): {payload.user_id}")
        logger.info(f"Тип события: {payload.notification_type}")
        logger.info(f"Текст: '{payload.message}'")
        logger.info("Статус каналов: Email [MOCKED OK], Telegram Bot [MOCKED OK]")
        logger.info("🔔" * 20 + "\n")

        return saved_notification

    async def get_user_notifications(self, user_id: int):
        return await self.repo.get_by_user(user_id)