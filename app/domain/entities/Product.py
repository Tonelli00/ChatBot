import uuid

class Product:
    def __init__(self,Name:str, TypeId:int,IsActive:bool = True,Id:uuid.UUID = None):
        self.Id = Id 
        self.Name = Name
        self.TypeId = TypeId 
        self.IsActive = IsActive