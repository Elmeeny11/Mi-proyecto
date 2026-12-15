"""Módulo de funciones para validar datos."""

import re

EDAD_MINIMA = 18


def puede_votar(edad):
    """Devuelve True si la edad es de 18 años o más."""
    return edad >= EDAD_MINIMA


def es_palindromo(texto):
    """Devuelve True si el texto se lee igual al derecho y al revés.

    Ignora espacios, mayúsculas, acentos y signos de puntuación.
    Un texto sin letras ni números devuelve False.
    """
    texto = texto.lower().translate(str.maketrans("áéíóúü", "aeiouu"))
    limpio = "".join(c for c in texto if c.isalnum())
    return limpio != "" and limpio == limpio[::-1]


def es_email_valido(email):
    """Devuelve True si el email tiene un formato básico válido.

    Formato: usuario@dominio.extension, sin espacios.
    """
    patron = r"[\w.+-]+@[\w-]+(\.[\w-]+)*\.[A-Za-z]{2,}"
    return re.fullmatch(patron, email) is not None
