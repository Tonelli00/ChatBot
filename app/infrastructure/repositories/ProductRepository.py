from app.application.Interfaces.Products.IProductRepository import IProductRepository
from app.domain.entities.Product import Product
from sqlalchemy import insert,update,delete,select
from app.infrastructure.persistence.configurations.ProductConfiguration import Products
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from app.infrastructure.mappers.ProductMapper import ProductMapper

class ProductRepository(IProductRepository):
    def __init__(self,context:AsyncSession,mapper:ProductMapper):
        self._context=context
        self._mapper=mapper

    async def create_product(self,product:Product ) -> Product:
        model = self._mapper.to_model(product)
        self._context.add(model)
        await self._context.commit()
        await self._context.refresh(model)
        return self._mapper.to_domain(model)

    async def get_all(self) -> list[Product]:
        result = await self._context.scalars(select(Products))
        products =  result.all()
        return [self._mapper.to_domain(product) for product in products]

    async def get_product_by_id(self,id:uuid.UUID) -> Product | None:
        product = await self._context.get(Products,id)
        return [self._mapper.to_domain(product) if product is not None else None]


    