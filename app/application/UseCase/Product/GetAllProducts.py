from app.application.Interfaces.Products.IProductRepository import IProductRepository
from app.application.DTOs.Product.Response.ProductResponseDTO import ProductResponseDTO
class GetAllProducts:
    def __init__(self,product_repo:IProductRepository):
        self._product_repo = product_repo
        
    async def get_all(self) -> list[ProductResponseDTO]:
        results = await self._product_repo.get_all()
        return [ProductResponseDTO(Id=result.Id,Name=result.Name,TypeId=result.TypeId) for result in results]
