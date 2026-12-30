from app.application.DTOs.Product.Request.CreateProductDTO import CreateProductDTO
from app.application.Interfaces.Products.IProductRepository import IProductRepository
from app.application.Interfaces.ProductType.IProductTypeRepository import IProductTypeRepository
from app.domain.entities.Product import Product

class CreateProduct:
    def __init__(self,product_repository: IProductRepository,product_type_repository: IProductTypeRepository): 
        self._product_repository = product_repository
        self._product_type_repository = product_type_repository
        #El _ Hace que sea privado. 

    async def create(self,request:CreateProductDTO) -> Product:
        #Validaciones
        product_type = await self._product_type_repository.get_by_id(request.TypeId)
        if(product_type is None):
            raise Exception("No existe este tipo de producto")
        #Creación del producto puntual
        product = Product(
            Name=request.Name,
            TypeId=request.TypeId,
            IsActive=True
            )
        #Persistencia
        return await self._product_repository.create_product(product)


