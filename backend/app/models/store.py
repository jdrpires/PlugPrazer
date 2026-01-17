import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from app.database import Base
import enum

class StoreType(str, enum.Enum):
    SELLER_STORE = "SELLER_STORE"
    PLATFORM_STORE = "PLATFORM_STORE"

class PlanStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

class Store(Base):
    __tablename__ = "stores"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    type = Column(SQLEnum(StoreType), nullable=False, default=StoreType.SELLER_STORE)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, nullable=False, index=True)
    logo_url = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    document_type = Column(String, nullable=True)
    document_number = Column(String, nullable=True)
    address = Column(JSON, nullable=True)
    payout_preferences = Column(JSON, nullable=True)
    plan_id = Column(UUID(as_uuid=True), ForeignKey("plans.id"), nullable=True)
    plan_started_at = Column(DateTime, nullable=True)
    plan_status = Column(SQLEnum(PlanStatus), default=PlanStatus.INACTIVE)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
