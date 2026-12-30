import uuid
from decimal import Decimal
class ProductVariant: 
    def __init__(self,Id:uuid.UUID | None,ProductId:uuid.UUID,Stock:int,Price:Decimal,SKU:str,Size:str,Color:str,IsActive:bool=True):
        self.Id = Id | None
        self.ProductId = ProductId
        self.Stock = Stock
        self.Price = Price
        self.SKU = SKU
        self.Size = Size
        self.Color = Color
        self.IsActive = IsActive
        