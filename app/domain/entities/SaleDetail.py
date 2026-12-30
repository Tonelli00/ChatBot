import uuid 
from decimal import Decimal
class SaleDetail:
    def __init__(self,Id:uuid.UUID | None,VariantId:uuid.UID,ProductSaleId:uuid.UUID,TotalItems:int,UnitPrice:Decimal):
        self.Id = Id | None
        self.VariantId = VariantId
        self.ProductSaleId = ProductSaleId | None
        self.TotalItems = TotalItems
        self.UnitPrice = UnitPrice
