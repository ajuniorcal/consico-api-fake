from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import EstoqueAtual
from schemas import PagedResponse, EstoqueAtualSchema

router = APIRouter(prefix="/api/v1/estoque-atual", tags=["Estoque Atual"])

@router.get("/", response_model=PagedResponse[EstoqueAtualSchema])
def listar_estoque(db: Session = Depends(get_db), page: int = 1, size: int = 50):
    offset = (page - 1) * size
    items = db.query(EstoqueAtual).offset(offset).limit(size).all()
    total = db.query(EstoqueAtual).count()
    return PagedResponse(
        hasNext=(page * size < total),
        items=items
    )
