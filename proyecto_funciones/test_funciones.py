"""Pruebas de los módulos matematicas y validaciones (con pytest)."""

import math

import pytest

import matematicas
import validaciones


def test_area_circulo():
    """El área se calcula bien, incluso con radio 0."""
    assert matematicas.area_circulo(1) == pytest.approx(math.pi)
    assert matematicas.area_circulo(0) == 0


def test_perimetro_circulo():
    """El perímetro se calcula bien."""
    assert matematicas.perimetro_circulo(1) == pytest.approx(2 * math.pi)
    assert matematicas.perimetro_circulo(0) == 0


def test_radio_negativo():
    """Un radio negativo produce un error."""
    with pytest.raises(ValueError):
        matematicas.area_circulo(-1)
    with pytest.raises(ValueError):
        matematicas.perimetro_circulo(-1)


def test_es_primo():
    """Distingue primos de no primos."""
    for n in (2, 3, 5, 13, 97):
        assert matematicas.es_primo(n)
    for n in (-7, 0, 1, 4, 9, 100):
        assert not matematicas.es_primo(n)


def test_factorial():
    """Calcula factoriales y rechaza negativos."""
    assert matematicas.factorial(0) == 1
    assert matematicas.factorial(1) == 1
    assert matematicas.factorial(5) == 120
    with pytest.raises(ValueError):
        matematicas.factorial(-1)


def test_puede_votar():
    """Se puede votar a partir de los 18 años."""
    assert validaciones.puede_votar(18)
    assert validaciones.puede_votar(40)
    assert not validaciones.puede_votar(17)
    assert not validaciones.puede_votar(-5)


def test_es_palindromo():
    """Ignora espacios, mayúsculas y acentos."""
    assert validaciones.es_palindromo("Anita lava la tina")
    assert validaciones.es_palindromo("Dábale arroz a la zorra el abad")
    assert not validaciones.es_palindromo("Python")
    assert not validaciones.es_palindromo("")


def test_es_email_valido():
    """Acepta emails con formato correcto y rechaza los demás."""
    assert validaciones.es_email_valido("ana@example.com")
    assert validaciones.es_email_valido("a.b@correo.edu.mx")
    for email in ("", "ana", "ana@", "@example.com", "ana@example",
                  "a na@example.com", "ana@@example.com"):
        assert not validaciones.es_email_valido(email)
