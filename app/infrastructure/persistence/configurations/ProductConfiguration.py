from typing import List

from sqlalchemy.orm import Mapped,mapped_column, relationship
from sqlalchemy import String,Uuid,Integer,Boolean,ForeignKey
from typing import TYPE_CHECKING
from app.infrastructure.config.config import Base,AutoIncUuid 
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.ProductTypeConfiguration import ProductType
    from app.infrastructure.persistence.configurations.ProductVariantConfiguration import ProductVariant



class Products(Base,AutoIncUuid):
    __tablename__= "Products"
    Name:Mapped[str] = mapped_column(String(50),nullable=False, unique=False)
    TypeId: Mapped[int] = mapped_column(ForeignKey("ProductsTypes.Id",ondelete="CASCADE"),nullable=False)
    IsActive: Mapped[bool] = mapped_column(Boolean,nullable=False,default=True)

    Type: Mapped["ProductType"] = relationship("ProductType",back_populates="Products")
    Variants: Mapped[List["ProductVariant"]] = relationship("ProductVariant",back_populates="Product")