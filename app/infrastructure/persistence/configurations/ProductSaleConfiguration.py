from typing import List

from sqlalchemy.orm import Mapped,mapped_column, relationship
from sqlalchemy import String,Uuid,Boolean,ForeignKey,Numeric
from typing import TYPE_CHECKING
import decimal
if TYPE_CHECKING:
    from app.infrastructure.persistence.configurations.SaleDetailConfiguration import SaleDetail
    from app.infrastructure.persistence.configurations.StockMovementConfiguration import StockMovement

from app.infrastructure.config.config import Base,AutoIncUuid 

class ProductSale(Base,AutoIncUuid):
    __tablename__ = "ProductsSales"
    TotalAmount:Mapped[decimal.Decimal] = mapped_column(Numeric(precision=10,scale=2),nullable=False)
    IsConfirmed: Mapped[bool] = mapped_column(Boolean,nullable=False,default=False)
    
    
    #Default = False porque el pedido siempre va a empezar como pendiente en caso de que no se 
    #Especifique lo contrario

    SalesDetails: Mapped[List["SaleDetail"]] = relationship("SaleDetail",back_populates="ProductSale")
    StockMovements:Mapped[List["StockMovement"]] = relationship("StockMovement",back_populates="ProductSale")
