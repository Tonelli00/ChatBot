import uuid
from datetime import datetime
class StockMovement: 
    def __init__(self,Id:uuid.UUID | None,VariantId:uuid.UUID,Quantity:int,Motive:str,Actor:str,CreatedAt:datetime,IdemponencyKey:str):
        self.Id = Id | None
        self.VariantId = VariantId
        self.Quantity = Quantity
        self.Motive = Motive
        self.Actor = Actor
        self.CreatedAt = CreatedAt
        self.IdemponencyKey = IdemponencyKey
        