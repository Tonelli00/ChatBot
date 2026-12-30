from fastapi import APIRouter
from app.application.DTOs.Product.Request.CreateProductDTO import CreateProductDTO
from app.application.UseCase.Product.CreateProduct import CreateProduct
from app.application.UseCase.Product.GetAllProducts import GetAllProducts

from dishka.integrations.fastapi import DishkaRoute,FromDishka
router = APIRouter(prefix="/api/v1/products",tags=["Products"],route_class=DishkaRoute)

@router.post("/",status_code=201)
async def create_product(request:CreateProductDTO,use_case:FromDishka[CreateProduct]):
    return await use_case.create(request)

@router.get("/all",status_code=200)
async def get_all(use_case:FromDishka[GetAllProducts]):
    return await use_case.get_all()