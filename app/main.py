from fastapi import FastAPI
from app.db.base import Base
from app.db.database import engine
from app.routers import cart_router, order_router, product_router
from app.models import product, order_item, cart_item, order

app = FastAPI(
    title="E-commerce API",
    description="E-commerce API with poetry",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(product_router.router)
app.include_router(cart_router.router)
app.include_router(order_router.router)
