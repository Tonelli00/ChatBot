from uuid import UUID
from decimal import Decimal
class ProductSale: 
    def __init__(self,Id:UUID,TotalAmount:Decimal,IsConfirmed:bool):
        self.Id = Id
        self.TotalAmount = TotalAmount
        self.IsConfirmed = IsConfirmed
         