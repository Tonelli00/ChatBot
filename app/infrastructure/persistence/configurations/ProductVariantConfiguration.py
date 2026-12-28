from typing import List

from sqlalchemy.orm import Mapped,mapped_column, relationship
from sqlalchemy import String,Integer,Boolean,ForeignKey,Numeric
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.ProductConfiguration import Products
    from app.infrastructure.persistence.configurations.SaleDetailConfiguration import SaleDetail
    from app.infrastructure.persistence.configurations.StockMovementConfiguration import StockMovement

import decimal,uuid
from app.infrastructure.config.config import Base,AutoIncUuid 

class ProductVariant(Base,AutoIncUuid):
    __tablename__="ProductsVariants"
    ProductId:Mapped[uuid.UUID] = mapped_column(ForeignKey("Products.Id"))
    Stock:Mapped[int] = mapped_column(Integer,nullable=False)
    Price: Mapped[decimal.Decimal] = mapped_column(Numeric(precision=10,scale=2),nullable=False)
    Size:Mapped[str] =  mapped_column(String(10),nullable=False)
    Color:Mapped[str] = mapped_column(String(10),nullable=False)
    IsActive: Mapped[bool] = mapped_column(Boolean,nullable=False,default=True)

    Product: Mapped["Products"] = relationship("Products",back_populates="Variants")
    SaleDetails : Mapped[List["SaleDetail"]] = relationship("SaleDetail",back_populates="ProductVariant")
    StockMovements: Mapped[List["StockMovement"]] = relationship("StockMovement",back_populates="ProductVariant")