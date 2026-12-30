from pydantic import BaseModel
import uuid
class ProductResponseDTO(BaseModel):
    Id:uuid.UUID 
    Name:str
    TypeId:int