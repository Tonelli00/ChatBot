from sqlalchemy.orm import Mapped,mapped_column, relationship
from sqlalchemy import String,Uuid,Integer,Boolean,ForeignKey,Numeric
from typing import TYPE_CHECKING
import decimal,uuid
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.ProductVariantConfiguration import ProductVariant
    from app.infrastructure.persistence.configurations.ProductSaleConfiguration import ProductSale

from app.infrastructure.config.config import Base,AutoIncUuid 

class SaleDetail(Base,AutoIncUuid):
    __tablename__="SalesDetails"
    VariantId: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True),ForeignKey("ProductsVariants.Id",ondelete="NO ACTION"),nullable=False)
    ProductSaleId: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True),ForeignKey("ProductsSales.Id",ondelete="NO ACTION"),nullable=False)
    TotalItems: Mapped[int] = mapped_column(Integer,nullable=False)
    UnitPrice: Mapped[decimal.Decimal] = mapped_column(Numeric(precision=10,scale=2),nullable=False)

    ProductVariant: Mapped["ProductVariant"] = relationship("ProductVariant",back_populates="SaleDetails")
    ProductSale:Mapped["ProductSale"] = relationship("ProductSale",back_populates="SalesDetails")
