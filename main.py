from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()#Carga las variables de entorno
from app.api.container import container
from app.api.ProductController import router as product_router
from app.api.ProductTypeController import router as product_type_router
from dishka.integrations.fastapi import setup_dishka
app = FastAPI()

app.include_router(product_router)
app.include_router(product_type_router)
setup_dishka(container,app)