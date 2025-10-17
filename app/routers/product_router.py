from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.db.database import get_db
from app.schemas.request.product_request import ProductCreateRequest, ProductUpdateRequest
from app.schemas.response.product_response import ProductResponse, GetAllProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/", response_model=GetAllProductResponse)
def get_products(db: Session = Depends(get_db)):
    return ProductService.get_all_products(db)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    result = ProductService.get_product_by_id(product_id, db)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product Not found")
    return result


@router.post("/", response_model=ProductResponse)
def create_product(request: ProductCreateRequest, db: Session = Depends(get_db)):
    return ProductService.create_product(request, db)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, request: ProductUpdateRequest, db: Session = Depends(get_db)):
    result = ProductService.update_product(product_id, request, db)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return result


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    ProductService.delete_product(product_id, db)

