from abc import ABC,abstractmethod
from app.domain.entities.Product import Product
import uuid 

class IProductRepository(ABC):
    @abstractmethod
    async def create_product(self,product:Product) -> Product:
        pass
    #-> Product: Nos indica que esta función va a retornar un objeto de tipo product.
    #En este caso, retorna el producto creado.

    @abstractmethod
    async def get_all(self) -> list[Product]:
        pass
    @abstractmethod
    async def get_product_by_id(self,id:uuid.UUID) -> Product:
        pass
        