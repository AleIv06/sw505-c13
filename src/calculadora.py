"""Módulo de operaciones aritméticas básicas para SW505."""


def suma(a: float, b: float) -> float:
    """Devuelve la suma de dos números.

    Args:
        a: Primer sumando.
        b: Segundo sumando.

    Returns:
        Resultado de a + b.
    """
    return a + b


def resta(a: float, b: float) -> float:
    """Devuelve la resta de dos números.

    Args:
        a: Minuendo.
        b: Sustraendo.

    Returns:
        Resultado de a - b.
    """
    return a - b


def multiplica(a: float, b: float) -> float:
    """Devuelve el producto de dos números.

    Args:
        a: Primer factor.
        b: Segundo factor.

    Returns:
        Resultado de a * b.
    """
    return a * b


def division(a: float, b: float) -> float:
    """Devuelve la división entre dos números.

    Args:
        a: Dividendo.
        b: Divisor (debe ser distinto de cero).

    Returns:
        Resultado de a / b.

    Raises:
        ValueError: Si el divisor b es igual a cero.
    """
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b


def calcular(x: float) -> float:
    """Evalúa una regla condicional sobre un valor numérico.

    Args:
        x: Valor de entrada a evaluar.

    Returns:
        0 si x <= 0, x * 2 si x > 10, o x + 1 en otro caso.
    """
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1
