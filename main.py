"""Demonstração em console da prova de conceito."""
from decimal import Decimal

from checkout import Checkout
from descontos import DescontoPercentual, DescontoValorFixo
from frete import FabricaFreteExpresso, FabricaFretePadrao
from modelos import Carrinho, Cliente, Produto


def imprimir(titulo: str, r: dict) -> None:
    print(f"\n=== {titulo} ===")
    print(f"Subtotal : R$ {r['subtotal']:>8.2f}")
    print(f"Cupom    : {r['cupom']} -> - R$ {r['desconto']:.2f}")
    print(f"Frete    : {r['frete']} -> R$ {r['valor_frete']:.2f}")
    print(f"TOTAL    : R$ {r['total']:>8.2f}")


def main() -> None:
    cliente = Cliente("Ana Souza", "ana@email.com", "NORDESTE")
    teclado = Produto("TEC-01", "Teclado mecânico", Decimal("189.90"), Decimal("0.9"))
    mouse = Produto("MOU-01", "Mouse sem fio", Decimal("79.90"), Decimal("0.2"))

    carrinho = Carrinho(cliente)
    carrinho.adicionar(teclado)
    carrinho.adicionar(mouse, 2)
    checkout = Checkout(carrinho)

    imprimir("1) Sem cupom, frete padrão (fábrica padrão)", checkout.resumo())

    checkout.aplicar_cupom(DescontoPercentual(Decimal("10")))
    imprimir("2) Cupom de 10% (troca de Strategy)", checkout.resumo())

    checkout.aplicar_cupom(DescontoValorFixo(Decimal("30"), minimo=Decimal("200")))
    checkout.escolher_frete(FabricaFreteExpresso())
    imprimir("3) Cupom fixo de R$ 30 + frete expresso (nova fábrica)", checkout.resumo())

    carrinho.adicionar(teclado)  # sobe o subtotal e ativa a regra de frete grátis
    checkout.escolher_frete(FabricaFretePadrao())
    imprimir("4) Subtotal maior: frete padrão vira grátis", checkout.resumo())


if __name__ == "__main__":
    main()
