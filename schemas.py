from pydantic import BaseModel, ConfigDict
from typing import List, Generic, TypeVar
from datetime import datetime

T = TypeVar("T")

class AuthResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class ProdutoSchema(BaseModel):
    id: int
    descricao: str
    seq_product: int
    price_sale: float
    quantity_available: float
    model_config = ConfigDict(from_attributes=True)

class FornecedorSchema(BaseModel):
    id: int
    nome: str
    cnpj: str
    status: str
    model_config = ConfigDict(from_attributes=True)

class EstoqueAtualSchema(BaseModel):
    id: int
    seq_product: int
    id_loja: int
    quantity_available: float
    quantity_reserved: float
    model_config = ConfigDict(from_attributes=True)

class EstoqueHistoricoSchema(BaseModel):
    id: int
    seq_product: int
    id_loja: int
    quantity_before: float
    quantity_after: float
    change_reason: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

# ---------- FALTAVA ESSE AQUI ----------
class VendaSchema(BaseModel):
    id: int
    seq_product: int
    id_loja: int
    quantidade: float
    valor_unitario: float
    data_venda: str

    model_config = ConfigDict(from_attributes=True)
# ----------------------------------------

class PagedResponse(BaseModel, Generic[T]):
    hasNext: bool
    items: List[T]
