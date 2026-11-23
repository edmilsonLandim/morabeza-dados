"""Laboratório 4 (Sessão 7): painel de vendas da Morabeza com pandas e NumPy.

Trabalha com as tabelas completas de 2024 e 2025: vendas, clientes e produtos.
"""
from pathlib import Path

import numpy as np
import pandas as pd


def carregar(pasta: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Lê vendas.csv, clientes.csv e produtos.csv da pasta, com os tipos certos."""
    pasta = Path(pasta)  # já feito: assim podes escrever pasta / "vendas.csv"
    vendas = pd.read_csv(pasta / "vendas.csv", parse_dates=["data"])
    clientes = pd.read_csv(pasta / "clientes.csv", parse_dates=["data_registo"])
    produtos = pd.read_csv(pasta / "produtos.csv")
    return vendas, clientes, produtos


def juntar(vendas: pd.DataFrame, clientes: pd.DataFrame, produtos: pd.DataFrame) -> pd.DataFrame:
    """Uma tabela única: cada venda com a ilha e o tipo do cliente, o produto e o total."""
    df = vendas.merge(clientes[["cliente_id", "tipo", "ilha"]], on="cliente_id", how="left")
    df = df.merge(produtos[["produto_id", "nome", "categoria"]], on="produto_id", how="left")
    df["total"] = df["quantidade"] * df["preco_unitario"]
    return df


def faturacao_mensal_por_ilha(df: pd.DataFrame) -> pd.DataFrame:
    """Tabela com uma linha por mês ("AAAA-MM"), uma coluna por ilha e a faturação nas células."""
    df = df.assign(mes=df["data"].dt.strftime("%Y-%m"))
    return df.pivot_table(index="mes", columns="ilha", values="total", aggfunc="sum", fill_value=0)


def top_produtos(df: pd.DataFrame, n: int = 5) -> pd.Series:
    """Os n produtos com maior faturação, do maior para o menor."""
    return df.groupby("nome")["total"].sum().sort_values(ascending=False).head(n)


def quota_por_tipo(df: pd.DataFrame) -> pd.Series:
    """Percentagem da faturação por tipo de cliente, arredondada a uma casa decimal."""
    por_tipo = df.groupby("tipo")["total"].sum()
    return (por_tipo / por_tipo.sum() * 100).round(1)


def aplicar_desconto(df: pd.DataFrame) -> pd.DataFrame:
    """Acrescenta total_com_desconto: 5% de desconto nas linhas com 20 ou mais unidades.

    Vetorizado com np.where, sem ciclos for.
    """
    df = df.copy()
    df["total_com_desconto"] = np.where(df["quantidade"] >= 20, df["total"] * 0.95, df["total"])
    return df


# ---------------------------------------------------------------- Extensão (opcional)

def otimizar_tipos(df: pd.DataFrame) -> pd.DataFrame:
    """Converte colunas de texto repetitivo em category e reduz os inteiros."""
    df = df.copy()
    for coluna in ["ilha", "tipo", "categoria", "nome", "produto_id", "cliente_id"]:
        df[coluna] = df[coluna].astype("category")
    for coluna in ["quantidade", "preco_unitario"]:
        df[coluna] = pd.to_numeric(df[coluna], downcast="integer")
    return df


def formato_longo(tabela: pd.DataFrame) -> pd.DataFrame:
    """Passa a tabela mensal (uma coluna por ilha) para formato longo: mes, ilha, total."""
    return tabela.reset_index().melt(id_vars="mes", var_name="ilha", value_name="total")
