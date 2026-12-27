from uuid import UUID
from decimal import Decimal
class ProductSale: 
    def __init__(self,Id:UUID,StockMovementId:UUID,TotalAmount:Decimal,IsConfirmed:bool):
        self.Id = Id
        self.TotalAmount = TotalAmount
        self.IsConfirmed = IsConfirmed
        self.StockMovementId = StockMovementId
        
         