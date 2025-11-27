import random
from datetime import datetime, timedelta

from database import Base, engine, SessionLocal
from models import Produto, Fornecedor, EstoqueAtual, EstoqueHistorico, Venda


NUM_PRODUTOS = 1000
NUM_FORNECEDORES = 20
LOJAS = [10, 20, 30, 40, 50]
DIAS_HISTORICO = 60


def gerar_fornecedores():
    fornecedores = []
    for i in range(1, NUM_FORNECEDORES + 1):
        fornecedores.append(
            Fornecedor(
                id=i,
                nome=f"Fornecedor {i:03d}",
                cnpj=f"{i:014d}",
                status="A",
            )
        )
    return fornecedores


def gerar_produtos():
    categorias = [
        "Arroz", "Feijao", "Macarrao", "Biscoito", "Refrigerante",
        "Detergente", "Sabao", "Carne", "Leite", "Cereal"
    ]
    produtos = []
    for i in range(1, NUM_PRODUTOS + 1):
        categoria = random.choice(categorias)
        descricao = f"{categoria} {i:05d}"
        preco = round(random.uniform(2.0, 80.0), 2)
        seq_product = 1000 + i
        quantity_available = 0.0
        produtos.append(
            Produto(
                id=i,
                descricao=descricao,
                seq_product=seq_product,
                price_sale=preco,
                quantity_available=quantity_available,
            )
        )
    return produtos


def distribuir_movimentacoes(
    produto, id_loja, base_date,
    historico, vendas, estoque_atual,
    historico_id_start, venda_id_start
):

    tem_movimento = random.random() < 0.7
    if not tem_movimento:
        return historico_id_start, venda_id_start

    # Quantidade final no estoque
    final_qty = random.randint(0, 300)

    # ---- VENDAS ----
    num_vendas = random.randint(1, 5)
    venda_quantidades = []
    total_sold = 0

    for _ in range(num_vendas):
        q = random.randint(1, 20)
        venda_quantidades.append(q)
        total_sold += q

    # total que entrou no estoque
    total_entry = final_qty + total_sold

    # DISTRIBUI DATAS DAS VENDAS
    pesos = [random.random() for _ in range(num_vendas)]
    soma_pesos = sum(pesos)
    venda_datas = [
        base_date + timedelta(days=int(DIAS_HISTORICO * (p / soma_pesos)))
        for p in pesos
    ]

    # ---- ENTRADAS ----
    num_entradas = random.randint(2, 6)
    pesos_e = [random.random() for _ in range(num_entradas)]
    soma_pesos_e = sum(pesos_e)

    entradas_quantidades = []
    acum = 0
    for idx, p in enumerate(pesos_e):
        if idx == num_entradas - 1:
            q = total_entry - acum
        else:
            q = int(total_entry * (p / soma_pesos_e))
        if q < 1:
            q = 1
        entradas_quantidades.append(q)
        acum += q

    entradas_datas = [
        base_date + timedelta(days=int(DIAS_HISTORICO * (p / soma_pesos_e)))
        for p in pesos_e
    ]

    # ============================
    # GERAR ENTRADAS NO HISTÓRICO
    # ============================

    current_stock = 0

    for q, d in zip(entradas_quantidades, entradas_datas):
        before = current_stock
        after = before + q
        current_stock = after

        historico.append(
            EstoqueHistorico(
                id=historico_id_start,
                seq_product=produto.seq_product,
                id_loja=id_loja,
                quantity_before=float(before),
                quantity_after=float(after),
                change_reason="Entrada",
                timestamp=d,
            )
        )
        historico_id_start += 1

    # ============================
    # GERAR VENDAS
    # ============================

    for q, d in zip(venda_quantidades, venda_datas):
        before = current_stock
        after = before - q
        current_stock = after

        vendas.append(
            Venda(
                id=venda_id_start,
                seq_product=produto.seq_product,
                id_loja=id_loja,
                quantidade=float(q),
                valor_unitario=produto.price_sale,
                data_venda=d,
            )
        )
        venda_id_start += 1

        # Histórico também registra a saída
        historico.append(
            EstoqueHistorico(
                id=historico_id_start,
                seq_product=produto.seq_product,
                id_loja=id_loja,
                quantity_before=float(before),
                quantity_after=float(after),
                change_reason="Venda",
                timestamp=d,
            )
        )
        historico_id_start += 1

    # ============================
    # ESTOQUE ATUAL
    # ============================

    quantity_reserved = (
        random.randint(0, min(20, final_qty)) if final_qty > 0 else 0
    )

    estoque_atual.append(
        EstoqueAtual(
            seq_product=produto.seq_product,
            id_loja=id_loja,
            quantity_available=float(final_qty),
            quantity_reserved=float(quantity_reserved),
        )
    )

    return historico_id_start, venda_id_start


def seed():
    random.seed(42)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    fornecedores = gerar_fornecedores()
    produtos = gerar_produtos()

    estoque_atual = []
    historico = []
    vendas = []

    historico_id = 1
    venda_id = 1
    base_date = datetime.utcnow() - timedelta(days=DIAS_HISTORICO)

    for produto in produtos:
        for loja in LOJAS:
            historico_id, venda_id = distribuir_movimentacoes(
                produto,
                loja,
                base_date,
                historico,
                vendas,
                estoque_atual,
                historico_id,
                venda_id,
            )

    db.add_all(fornecedores)
    db.add_all(produtos)
    db.add_all(estoque_atual)
    db.add_all(historico)
    db.add_all(vendas)

    db.commit()
    db.close()
