from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Venda
from schemas import VendaSchema, PagedResponse

router = APIRouter(prefix="/api/v1/vendas")

@router.get("/", response_model=PagedResponse[VendaSchema])
def listar_vendas(db: Session = Depends(get_db), page: int = 1, size: int = 50):
    query = db.query(Venda)
    total = query.count()

    items = (
        query
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return PagedResponse(
        hasNext=(page * size < total),
        items=items
    )
