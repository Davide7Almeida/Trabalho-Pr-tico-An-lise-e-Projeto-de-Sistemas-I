"""Modelos de domínio do carrinho de compras."""
from __future__ import annotations
from dataclasses import dataclass, field
from decimal import Decimal


@dataclass(frozen=True)
class Produto:
    sku: str
    nome: str
    preco: Decimal
    peso_kg: Decimal


@dataclass
class ItemCarrinho:
    produto: Produto
    quantidade: int

    def subtotal(self) -> Decimal:
        return self.produto.preco * self.quantidade

    def peso_total(self) -> Decimal:
        return self.produto.peso_kg * self.quantidade


@dataclass
class Cliente:
    nome: str
    email: str
    regiao: str  # "SUL", "SUDESTE", "NORDESTE"...


@dataclass
class Carrinho:
    cliente: Cliente
    # Composição: os itens só existem dentro do carrinho.
    itens: list[ItemCarrinho] = field(default_factory=list)

    def adicionar(self, produto: Produto, quantidade: int = 1) -> None:
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser positiva.")
        for item in self.itens:
            if item.produto.sku == produto.sku:
                item.quantidade += quantidade
                return
        self.itens.append(ItemCarrinho(produto, quantidade))

    def subtotal(self) -> Decimal:
        return sum((i.subtotal() for i in self.itens), Decimal("0"))

    def peso_total(self) -> Decimal:
        return sum((i.peso_total() for i in self.itens), Decimal("0"))
