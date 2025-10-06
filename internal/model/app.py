import uuid
from datetime import datetime

from sqlalchemy import (Column, UUID, String, Text, DateTime, PrimaryKeyConstraint, Index)

from internal.extension.database_extension import db


class App(db.Model):
    """AI应用基础模型类"""
    __tablename__ = "app"
    __table_args__ = (
        Index("idx_app_account_id", "account_id"),
    )
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    account_id = Column(UUID, nullable=False)
    name = Column(String(255), default="", nullable=False)
    icon = Column(String(255), default="", nullable=False)
    description = Column(Text, default="", nullable=False)
    update_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    create_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
