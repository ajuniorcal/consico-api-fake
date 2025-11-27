from schemas import FornecedorSchema, PagedResponse
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Fornecedor

router = APIRouter(prefix="/api/v1/fornecedores", tags=["Fornecedores"])

@router.get("/", response_model=PagedResponse[FornecedorSchema])
def listar_fornecedores(page: int = 1, size: int = 50, db: Session = Depends(get_db)):
    offset = (page - 1) * size

    total = db.query(Fornecedor).count()
    fornecedores = (
        db.query(Fornecedor)
        .offset(offset)
        .limit(size)
        .all()
    )

    items = [FornecedorSchema.model_validate(f) for f in fornecedores]

    return PagedResponse(
        hasNext=(page * size < total),
        items=items
    )
