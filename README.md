# Consinco API Fake

Esta API foi criada para simular parte das funcionalidades do sistema Consinco (TOTVS) com o objetivo de permitir o desenvolvimento e validação do processo ETL utilizado no desafio técnico.  
Como não havia acesso a uma instância real do Consinco, esta API fake fornece endpoints que reproduzem a estrutura dos dados esperados, incluindo paginação, formatos e campos utilizados no ambiente real.

A API expõe dados fictícios mas consistentes para os seguintes recursos:

- Produtos
- Fornecedores
- Estoque atual
- Estoque histórico
- Vendas

Os dados são servidos com paginação (`hasNext`, `items`) no mesmo formato utilizado pela API oficial, permitindo que operações de coleta, transformação e carga sejam testadas de forma realista.

## Endpoints principais
GET /produtos
GET /fornecedores
GET /estoque-atual
GET /estoque-historico
GET /vendas

Cada endpoint retorna um objeto no formato:

```bash
{
"hasNext": boolean,
"items": [...]
}
```

## Objetivo

Prover um ambiente controlado e totalmente local para validar:

- Paginação
- Mapeamento entre JSON da API e models SQLAlchemy
- Fluxo completo do ETL
- Regras de deduplicação e carga incremental

Esta API não representa o Consinco real, mas replica o formato necessário para o funcionamento correto do ETL desenvolvido para o desafio.

## Observação

Todos os dados são estáticos e gerados via `fake_data.py`, servindo apenas para fins de teste e demonstração.