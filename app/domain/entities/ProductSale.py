import uuid
from decimal import Decimal
class ProductSale: 
    def __init__(self,Id:uuid.UUID | None,StockMovementId:uuid.UUID,TotalAmount:Decimal,IsConfirmed:bool):
        self.Id = Id | None
        self.TotalAmount = TotalAmount
        self.IsConfirmed = IsConfirmed
        self.StockMovementId = StockMovementId | None
        
         