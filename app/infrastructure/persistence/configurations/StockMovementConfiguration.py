from app.infrastructure.config.config import Base,AutoIncUuid 
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey,Integer,String,DateTime
from typing import TYPE_CHECKING
import uuid,datetime
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.ProductSaleConfiguration import ProductSale
    from app.infrastructure.persistence.configurations.ProductVariantConfiguration import ProductVariant

class StockMovement(Base,AutoIncUuid):
    __tablename__="StockMovements"
    VariantId: Mapped[uuid.UUID] = mapped_column(ForeignKey("ProductsVariants.Id"),nullable=False)
    ProductSaleId: Mapped[uuid.UUID] = mapped_column(ForeignKey("ProductsSales.Id"),nullable=False)
    Quantity:Mapped[int] = mapped_column(Integer,nullable=False)
    Motive:Mapped[str] = mapped_column(String(100),nullable=True)
    Actor:Mapped[str] = mapped_column(String(100),nullable=True)
    CreatedAt:Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True),nullable=False) 
    IdemponencyKey:Mapped[str] = mapped_column(String(100),nullable=False)

    ProductSale: Mapped["ProductSale"] = relationship("ProductSale",back_populates="StockMovements")
    ProductVariant: Mapped["ProductVariant"] = relationship("ProductVariant",back_populates="StockMovements")
