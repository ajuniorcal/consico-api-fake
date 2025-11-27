from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Produto
from schemas import ProdutoSchema, PagedResponse

router = APIRouter(prefix="/api/v1/produtos")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=PagedResponse[ProdutoSchema])
def listar_produtos(db: Session = Depends(get_db), page: int = 1, size: int = 50):
    items = db.query(Produto).offset((page - 1) * size).limit(size).all()
    total = db.query(Produto).count()

    return {
        "hasNext": page * size < total,
        "items": items
    }