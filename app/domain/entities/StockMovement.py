from uuid import UUID
from datetime import datetime
class StockMovement: 
    def __init__(self,Id:UUID,VariantId:UUID,Quantity:int,Motive:str,Actor:str,CreatedAt:datetime,IdemponencyKey:str):
        self.Id = Id
        self.VariantId = VariantId
        self.Quantity = Quantity
        self.Motive = Motive
        self.Actor = Actor
        self.CreatedAt = CreatedAt
        self.IdemponencyKey = IdemponencyKey
        