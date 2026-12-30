from fastapi import APIRouter
from app.application.UseCase.ProductType.CreateProductType import CreateProductType
from dishka.integrations.fastapi import DishkaRoute,FromDishka
router = APIRouter(prefix="/api/v1/product-types",tags=["Product-Types"],route_class=DishkaRoute)

@router.post("/",status_code=201)
async def create_product_type(name:str,use_case:FromDishka[CreateProductType]):
    return await use_case.create_product_type(name)