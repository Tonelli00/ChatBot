from uuid import UUID
from decimal import Decimal
class SaleDetail:
    def __init__(self,Id:UUID,VariantId:UUID,ProductSaleId:UUID,TotalItems:int,UnitPrice:Decimal):
        self.Id = Id
        self.VariantId = VariantId
        self.ProductSaleId = ProductSaleId
        self.TotalItems = TotalItems
        self.UnitPrice = UnitPrice
