from pydantic import BaseModel

class CreateProductDTO(BaseModel):
    Name:str
    TypeId:int
