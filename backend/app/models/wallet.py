import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from app.database import Base
import enum

class LedgerEntryType(str, enum.Enum):
    SALE_CREDIT = "SALE_CREDIT"
    MAINTENANCE_FEE_DEBIT = "MAINTENANCE_FEE_DEBIT"
    HIGHLIGHT_FEE_DEBIT = "HIGHLIGHT_FEE_DEBIT"
    PAYOUT_DEBIT = "PAYOUT_DEBIT"
    ADJUSTMENT = "ADJUSTMENT"

class WalletLedger(Base):
    __tablename__ = "wallet_ledger"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = Column(UUID(as_uuid=True), ForeignKey("stores.id"), nullable=False, index=True)
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=True)
    order_item_id = Column(UUID(as_uuid=True), ForeignKey("order_items.id"), nullable=True)
    entry_type = Column(SQLEnum(LedgerEntryType), nullable=False)
    amount_cents = Column(Integer, nullable=False)  # positive = credit, negative = debit
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    metadata = Column(JSON, nullable=True)
