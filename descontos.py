"""PADRÃO STRATEGY (comportamental): cálculo de desconto por cupom."""
from abc import ABC, abstractmethod
from decimal import Decimal

from modelos import Carrinho


class EstrategiaDesconto(ABC):
    """Interface comum: todo cupom sabe calcular o seu desconto."""

    @abstractmethod
    def calcular(self, carrinho: Carrinho) -> Decimal:
        ...

    @abstractmethod
    def descricao(self) -> str:
        ...


class SemDesconto(EstrategiaDesconto):
    def calcular(self, carrinho: Carrinho) -> Decimal:
        return Decimal("0")

    def descricao(self) -> str:
        return "Sem cupom"


class DescontoPercentual(EstrategiaDesconto):
    def __init__(self, percentual: Decimal):
        self.percentual = percentual

    def calcular(self, carrinho: Carrinho) -> Decimal:
        return (carrinho.subtotal() * self.percentual / 100).quantize(Decimal("0.01"))

    def descricao(self) -> str:
        return f"{self.percentual}% de desconto"


class DescontoValorFixo(EstrategiaDesconto):
    def __init__(self, valor: Decimal, minimo: Decimal = Decimal("0")):
        self.valor = valor
        self.minimo = minimo

    def calcular(self, carrinho: Carrinho) -> Decimal:
        if carrinho.subtotal() < self.minimo:
            return Decimal("0")
        return min(self.valor, carrinho.subtotal())

    def descricao(self) -> str:
        return f"R$ {self.valor} de desconto (compras acima de R$ {self.minimo})"
