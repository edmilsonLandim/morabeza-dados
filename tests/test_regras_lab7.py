"""Lab 7 · Parte A · OS TEUS TESTES às regras de negócio.

Cada teste recebe a fixture `regras` (vem do conftest.py) e usa as funções assim:
    regras.margem(...), regras.classe_cliente(...), regras.desconto(...)

Corre:      pytest tests/test_regras_lab7.py -v        (todos têm de passar)
Depois:     python scripts/cacar_mutantes.py           (têm de apanhar os 4 mutantes)
"""
import pytest


# ---------------------------------------------------------------- MODELO (vem feito)
# Um teste com parametrize: a mesma função de teste corre 3 vezes, uma por linha.
@pytest.mark.parametrize(
    "preco, custo, esperado",
    [
        (100, 60, 0.4),     # valor normal
        (250, 200, 0.2),    # outro valor normal
        (80, 80, 0.0),      # fronteira: vender ao preço de custo
    ],
)
def test_margem_valores_normais(regras, preco, custo, esperado):
    assert regras.margem(preco, custo) == esperado


# ---------------------------------------------------------------- A TUA VEZ
def test_margem_preco_zero_da_erro(regras):
    with pytest.raises(ValueError):
        regras.margem(0, 50)


@pytest.mark.parametrize(
    "faturacao, esperado",
    [
        (0, "Bronze"),              # o mínimo
        (99_999, "Bronze"),         # fronteira: um abaixo de Prata
        (100_000, "Prata"),         # fronteira: começa Prata
        (499_999, "Prata"),         # fronteira: um abaixo de Ouro
        (500_000, "Ouro"),          # fronteira: começa Ouro
        (2_000_000, "Ouro"),        # valor normal, bem acima
    ],
)
def test_classe_cliente(regras, faturacao, esperado):
    assert regras.classe_cliente(faturacao) == esperado


def test_classe_negativa_da_erro(regras):
    with pytest.raises(ValueError):
        regras.classe_cliente(-1)


@pytest.mark.parametrize(
    "quantidade, classe, esperado",
    [
        (5, "Bronze", 0.0),         # menos de 10: sem desconto
        (10, "Bronze", 0.05),       # fronteira: começa o desconto
        (50, "Prata", 0.10),        # fronteira: desconto maior
        (10, "Ouro", 0.10),         # 0.05 + 0.05 do Ouro
        (50, "Ouro", 0.12),         # o máximo: 0.10 + 0.05 fica em 0.12
    ],
)
def test_desconto(regras, quantidade, classe, esperado):
    assert regras.desconto(quantidade, classe) == esperado
