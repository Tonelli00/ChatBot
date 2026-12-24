from uuid import UUID

class Product:
    def __init__(self,Id:UUID, Name:str, TypeId:UUID,IsActive:bool = True):
        self.Id = Id
        self.Name = Name
        self.TypeId = TypeId 
        self.IsActive = IsActive
