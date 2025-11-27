from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import EstoqueHistorico
from schemas import PagedResponse, EstoqueHistoricoSchema

router = APIRouter(prefix="/api/v1/estoque-historico", tags=["Estoque Histórico"])

@router.get("/", response_model=PagedResponse[EstoqueHistoricoSchema])
def listar_historico(db: Session = Depends(get_db), page: int = 1, size: int = 50):
    offset = (page - 1) * size

    items = (
        db.query(EstoqueHistorico)
        .offset(offset)
        .limit(size)
        .all()
    )

    total = db.query(EstoqueHistorico).count()

    return PagedResponse(
        hasNext=(page * size < total),
        items=items
    )
