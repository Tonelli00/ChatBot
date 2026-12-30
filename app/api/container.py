# app/api/container.py
import os
from collections.abc import AsyncIterable

from dishka import Provider, Scope, provide, make_async_container
from sqlalchemy.ext.asyncio import (
    AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine,
)

from app.application.Interfaces.Products.IProductRepository import IProductRepository
from app.application.Interfaces.ProductType.IProductTypeRepository import IProductTypeRepository

from app.application.UseCase.Product.CreateProduct import CreateProduct
from app.application.UseCase.Product.GetAllProducts import GetAllProducts


from app.application.UseCase.ProductType.CreateProductType import CreateProductType


from app.infrastructure.repositories.ProductRepository import ProductRepository
from app.infrastructure.repositories.ProductTypeRepository import ProductTypeRepository
from app.infrastructure.mappers.ProductMapper import ProductMapper
from app.infrastructure.mappers.ProductTypeMapper import ProductTypeMapper


#Es como un program.cs de .NET
class AppProvider(Provider):
    @provide(scope=Scope.APP)
    async def engine(self) -> AsyncIterable[AsyncEngine]:
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise RuntimeError("Falta configurar DATABASE_URL")
        engine = create_async_engine(database_url, pool_pre_ping=True)
        yield engine
        await engine.dispose()

    @provide(scope=Scope.APP)
    def session_factory(self, engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
        return async_sessionmaker(engine, expire_on_commit=False)

    @provide(scope=Scope.REQUEST)
    async def session(
        self, factory: async_sessionmaker[AsyncSession]
    ) -> AsyncIterable[AsyncSession]:
        async with factory() as session:
            yield session

    #Repos
    product_repo = provide(ProductRepository, provides=IProductRepository, scope=Scope.REQUEST)
    type_repo = provide(ProductTypeRepository, provides=IProductTypeRepository, scope=Scope.REQUEST)
    
    #Mappers
    product_mapper = provide(ProductMapper, scope=Scope.APP)
    product_type_mapper = provide(ProductTypeMapper,scope=Scope.APP)

    
    #Casos de uso - PRODUCT
    create_product = provide(CreateProduct, scope=Scope.REQUEST)
    get_all = provide(GetAllProducts,scope=Scope.REQUEST)

    #Casos de uso - PRODUCT TYPE    
    create_product_type = provide(CreateProductType,scope=Scope.REQUEST)


container = make_async_container(AppProvider())