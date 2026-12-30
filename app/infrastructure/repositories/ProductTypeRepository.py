from app.application.Interfaces.ProductType.IProductTypeRepository import IProductTypeRepository
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.infrastructure.mappers.ProductTypeMapper import ProductTypeMapper
from app.domain.entities.ProductType import ProductType
from app.infrastructure.persistence.configurations.ProductTypeConfiguration import ProductType as ProductTypeTable

class ProductTypeRepository(IProductTypeRepository):
    def __init__(self,context:AsyncSession,mapper:ProductTypeMapper):
        self._context = context
        self._mapper = mapper
    
    async def create(self,productType:ProductType)->ProductType:
        model = self._mapper.to_model(productType)
        self._context.add(model)
        await self._context.commit()
        await self._context.refresh(model)
        return self._mapper.to_domain(model)
    
    async def get_by_id(self,id:int) -> ProductType:
        productType = await self._context.get(ProductTypeTable,id)
        return [self._mapper.to_domain(productType) if productType is not None else None]
    
    async def get_all(self) -> list[ProductType]:
        productTypes = await self._context.scalars(select(ProductTypeTable))
        return [self._mapper.to_domain(productType) for productType in productTypes]
    
        