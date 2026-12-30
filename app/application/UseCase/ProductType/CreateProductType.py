from app.application.Interfaces.ProductType.IProductTypeRepository import IProductTypeRepository
from app.domain.entities.ProductType import ProductType
class CreateProductType:
    def __init__(self,product_type_repo:IProductTypeRepository):
        self._product_type_repo = product_type_repo

    async def create_product_type(self,name:str) -> ProductType:
        if name is None:
            raise Exception("Ingrese un nombre válido")
        product_type = ProductType(Name=name)
        return await self._product_type_repo.create(product_type)