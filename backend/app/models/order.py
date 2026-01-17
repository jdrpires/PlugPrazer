import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from app.database import Base
import enum

class OrderStatus(str, enum.Enum):
    CREATED = "CREATED"
    PAID = "PAID"
    CANCELLED = "CANCELLED"
    SHIPPED = "SHIPPED"
    DELIVERED = "DELIVERED"

class PaymentStatus(str, enum.Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    FAILED = "FAILED"

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    buyer_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    status = Column(SQLEnum(OrderStatus), nullable=False, default=OrderStatus.CREATED)
    total_cents = Column(Integer, nullable=False)
    payment_method = Column(String, nullable=True)
    payment_status = Column(SQLEnum(PaymentStatus), nullable=False, default=PaymentStatus.PENDING)
    shipping_address = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class OrderItem(Base):
    __tablename__ = "order_items"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    store_id = Column(UUID(as_uuid=True), ForeignKey("stores.id"), nullable=False)
    title_snapshot = Column(String, nullable=False)
    unit_price_cents = Column(Integer, nullable=False)
    qty = Column(Integer, nullable=False)
    line_total_cents = Column(Integer, nullable=False)
    plan_snapshot_name = Column(String, nullable=True)
    maintenance_fee_bps_snapshot = Column(Integer, nullable=True)
    maintenance_fee_cents = Column(Integer, nullable=False, default=0)
    highlight_type_snapshot = Column(String, nullable=True)
    highlight_fee_bps_snapshot = Column(Integer, nullable=True)
    highlight_cap_cents_snapshot = Column(Integer, nullable=True)
    highlight_fee_cents = Column(Integer, nullable=False, default=0)
    seller_net_cents = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
