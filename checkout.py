"""Contexto do Strategy: o Checkout delega os cálculos às estratégias."""
from decimal import Decimal

from descontos import EstrategiaDesconto, SemDesconto
from frete import FabricaFrete, FabricaFretePadrao, FabricaFreteGratis
from modelos import Carrinho

LIMITE_FRETE_GRATIS = Decimal("400.00")


class Checkout:
    def __init__(self, carrinho: Carrinho):
        self.carrinho = carrinho
        self.desconto: EstrategiaDesconto = SemDesconto()
        self.fabrica_frete: FabricaFrete = FabricaFretePadrao()

    def aplicar_cupom(self, desconto: EstrategiaDesconto) -> None:
        self.desconto = desconto  # troca a estratégia em tempo de execução

    def escolher_frete(self, fabrica: FabricaFrete) -> None:
        self.fabrica_frete = fabrica

    def resumo(self) -> dict:
        subtotal = self.carrinho.subtotal()
        valor_desconto = self.desconto.calcular(self.carrinho)
        # Regra de negócio: acima do limite, o frete padrão vira grátis.
        fabrica = self.fabrica_frete
        if isinstance(fabrica, FabricaFretePadrao) and subtotal - valor_desconto >= LIMITE_FRETE_GRATIS:
            fabrica = FabricaFreteGratis()
        desc_frete, valor_frete = fabrica.cotar(self.carrinho)
        return {
            "subtotal": subtotal,
            "cupom": self.desconto.descricao(),
            "desconto": valor_desconto,
            "frete": desc_frete,
            "valor_frete": valor_frete,
            "total": subtotal - valor_desconto + valor_frete,
        }
