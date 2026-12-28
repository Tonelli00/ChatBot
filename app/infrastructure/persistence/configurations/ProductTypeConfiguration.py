from typing import List

from sqlalchemy.orm import Mapped,mapped_column, relationship
from sqlalchemy import String,Uuid,Integer,Boolean,ForeignKey
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.ProductConfiguration import Products
from app.infrastructure.config.config import Base,AutoIncInt 

class ProductType(Base, AutoIncInt):
    __tablename__ = "ProductsTypes"
    Name:Mapped[str] = mapped_column(String(20),nullable=False)

    Products:Mapped[List["Products"]] = relationship("Products",back_populates="Type")

