from sqlalchemy import Column, Integer, Float, String, DateTime
from database import Base

class Produto(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String)
    seq_product = Column(Integer)
    price_sale = Column(Float)
    quantity_available = Column(Float)

class Fornecedor(Base):
    __tablename__ = "fornecedores"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    cnpj = Column(String)
    status = Column(String)

class EstoqueAtual(Base):
    __tablename__ = "estoque_atual"
    id = Column(Integer, primary_key=True, index=True)
    seq_product = Column(Integer)
    id_loja = Column(Integer)
    quantity_available = Column(Float)
    quantity_reserved = Column(Float)

class EstoqueHistorico(Base):
    __tablename__ = "estoque_historico"
    id = Column(Integer, primary_key=True, index=True)
    seq_product = Column(Integer)
    id_loja = Column(Integer)
    quantity_before = Column(Float)
    quantity_after = Column(Float)
    change_reason = Column(String)
    timestamp = Column(DateTime)


class Venda(Base):
    __tablename__ = "vendas"
    id = Column(Integer, primary_key=True, index=True)
    seq_product = Column(Integer)
    id_loja = Column(Integer)
    quantidade = Column(Float)
    valor_unitario = Column(Float)
    data_venda = Column(String)
