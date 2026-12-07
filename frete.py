"""PADRÕES STRATEGY (comportamental) e FACTORY METHOD (criacional) para o frete."""
from abc import ABC, abstractmethod
from decimal import Decimal

from modelos import Carrinho


# ---------- Strategy: produtos (algoritmos de cálculo) ----------
class EstrategiaFrete(ABC):
    @abstractmethod
    def calcular(self, carrinho: Carrinho) -> Decimal:
        ...

    @abstractmethod
    def descricao(self) -> str:
        ...


class FretePadrao(EstrategiaFrete):
    def calcular(self, carrinho: Carrinho) -> Decimal:
        return Decimal("12.00") + Decimal("3.50") * carrinho.peso_total()

    def descricao(self) -> str:
        return "Frete padrão (5 a 8 dias úteis)"


class FreteExpresso(EstrategiaFrete):
    def calcular(self, carrinho: Carrinho) -> Decimal:
        return Decimal("25.00") + Decimal("6.00") * carrinho.peso_total()

    def descricao(self) -> str:
        return "Frete expresso (1 a 2 dias úteis)"


class FreteGratis(EstrategiaFrete):
    def calcular(self, carrinho: Carrinho) -> Decimal:
        return Decimal("0")

    def descricao(self) -> str:
        return "Frete grátis"


# ---------- Factory Method: criadores ----------
class FabricaFrete(ABC):
    """Criador: declara o método fábrica e usa o produto sem conhecer a classe concreta."""

    @abstractmethod
    def criar_frete(self) -> EstrategiaFrete:  # <- Factory Method
        ...

    def cotar(self, carrinho: Carrinho) -> tuple[str, Decimal]:
        frete = self.criar_frete()
        return frete.descricao(), frete.calcular(carrinho).quantize(Decimal("0.01"))


class FabricaFretePadrao(FabricaFrete):
    def criar_frete(self) -> EstrategiaFrete:
        return FretePadrao()


class FabricaFreteExpresso(FabricaFrete):
    def criar_frete(self) -> EstrategiaFrete:
        return FreteExpresso()


class FabricaFreteGratis(FabricaFrete):
    def criar_frete(self) -> EstrategiaFrete:
        return FreteGratis()
