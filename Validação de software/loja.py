def calcular_total(valor, tipo_cliente):
    if valor <= 0:
        raise ValueError("O valor deve ser maior que zero")

    if tipo_cliente not in ("comum", "premium"):
        raise ValueError("Tipo de cliente inválido")

    desconto = 0

    if tipo_cliente == "premium":
        if valor >= 200:
            desconto = 0.10
    else:
        if valor >= 300:
            desconto = 0.05

    total = valor * (1 - desconto)
    return round(total, 2)