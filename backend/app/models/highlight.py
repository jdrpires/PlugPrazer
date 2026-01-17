import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from app.database import Base
import enum

class HighlightType(str, enum.Enum):
    PER_SALE = "PER_SALE"
    PACKAGE_NEXT_10 = "PACKAGE_NEXT_10"

class ProductHighlight(Base):
    __tablename__ = "product_highlights"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    store_id = Column(UUID(as_uuid=True), ForeignKey("stores.id"), nullable=False)
    highlight_type = Column(SQLEnum(HighlightType), nullable=False)
    percent_bps = Column(Integer, nullable=False)
    cap_cents = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)

class StoreHighlightPackage(Base):
    __tablename__ = "store_highlight_packages"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = Column(UUID(as_uuid=True), ForeignKey("stores.id"), nullable=False)
    remaining_count = Column(Integer, nullable=False, default=10)
    percent_bps = Column(Integer, nullable=False)
    cap_cents = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
