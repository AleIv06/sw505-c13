def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplica(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b


def calcular(x):
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1
