from abc import ABC,abstractmethod
from app.domain.entities.ProductType import ProductType

class IProductTypeRepository(ABC):

    @abstractmethod
    def get_all() -> list[ProductType]:
        pass

    @abstractmethod
    def get_by_id(id:int) -> ProductType:
        pass

    @abstractmethod
    def create(productType:ProductType) -> ProductType:
        pass
    

