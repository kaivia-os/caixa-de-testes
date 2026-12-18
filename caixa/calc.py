"""Funções fictícias e simples, só para exercitar testes."""


def soma(a: float, b: float) -> float:
    """Soma dois números."""
    return a + b


def media(valores: list[float]) -> float:
    """Média aritmética. Lista vazia é erro."""
    if not valores:
        raise ValueError("lista vazia")
    return sum(valores) / len(valores)


def total_pedido(itens: list[tuple[str, int, float]]) -> float:
    """Total de um pedido sintético: (produto, quantidade, preço unitário)."""
    total = 0.0
    for _produto, quantidade, preco in itens:
        if quantidade < 0 or preco < 0:
            raise ValueError("quantidade e preço não podem ser negativos")
        total += quantidade * preco
    return round(total, 2)
