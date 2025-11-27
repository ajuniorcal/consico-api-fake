from fastapi import FastAPI
from contextlib import asynccontextmanager

from routers import auth, produtos, fornecedores, estoque_atual, estoque_historico, vendas
from fake_data import seed


@asynccontextmanager
async def lifespan(app: FastAPI):
    seed()
    yield


app = FastAPI(
    title="Consinco API Fake",
    lifespan=lifespan
)

app.include_router(auth.router)
app.include_router(produtos.router)
app.include_router(fornecedores.router)
app.include_router(estoque_atual.router)
app.include_router(estoque_historico.router)
app.include_router(vendas.router)
