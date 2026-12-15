"""Módulo de funciones matemáticas."""

import math


def area_circulo(radio):
    """Devuelve el área de un círculo (pi por radio al cuadrado).

    Lanza ValueError si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * radio ** 2


def perimetro_circulo(radio):
    """Devuelve el perímetro de un círculo (2 por pi por radio).

    Lanza ValueError si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n):
    """Devuelve True si n es primo y False en caso contrario."""
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


def factorial(n):
    """Devuelve el factorial de n.

    Lanza ValueError si n es negativo.
    """
    if n < 0:
        raise ValueError("No existe el factorial de un número negativo.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado
