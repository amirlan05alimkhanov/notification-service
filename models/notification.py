from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from database.connection import Base

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)       # Кому предназначено уведомление
    message = Column(String, nullable=False)         # Текст сообщения
    notification_type = Column(String(50))           # task_accepted, contract_signed, payment_received
    is_read = Column(Boolean, default=False)         # Прочитано ли пользователем
    created_at = Column(DateTime, server_default=func.now())