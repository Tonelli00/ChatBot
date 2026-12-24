from uuid import UUID
from decimal import Decimal
class ProductVariant: 
    def __init__(self,Id:UUID,ProductId:UUID,Stock:int,Price:Decimal,Size:str,Color:str,IsActive:bool=True):
        self.Id = Id
        self.ProductId = ProductId
        self.Stock = Stock
        self.Price = Price
        self.Size = Size
        self.Color = Color
        self.IsActive = IsActive
        