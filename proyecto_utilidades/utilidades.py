"""Módulo de utilidades para fechas, texto y nombres."""

import calendar
import re
from datetime import datetime, timedelta

FORMATO = "%Y-%m-%d"


def fecha_semana_despues(fecha_str):
    """Devuelve la fecha que está una semana después.

    Recibe y devuelve texto en formato "YYYY-MM-DD".
    Lanza ValueError si la fecha no es válida.
    """
    fecha = datetime.strptime(fecha_str, FORMATO).date()
    return (fecha + timedelta(weeks=1)).isoformat()


def fecha_mes_antes(fecha_str):
    """Devuelve la fecha que está un mes antes.

    Recibe y devuelve texto en formato "YYYY-MM-DD". Si el día no existe
    en el mes anterior, usa el último día de ese mes
    (31 de marzo pasa a 28 o 29 de febrero).
    Lanza ValueError si la fecha no es válida.
    """
    fecha = datetime.strptime(fecha_str, FORMATO).date()
    if fecha.month == 1:
        anio, mes = fecha.year - 1, 12
    else:
        anio, mes = fecha.year, fecha.month - 1
    ultimo_dia = calendar.monthrange(anio, mes)[1]
    return fecha.replace(year=anio, month=mes,
                         day=min(fecha.day, ultimo_dia)).isoformat()


def comparar_cadenas(cad1, cad2):
    """Compara dos cadenas.

    Devuelve una tupla de tres booleanos: misma longitud, son iguales,
    son iguales ignorando mayúsculas.
    """
    misma_longitud = len(cad1) == len(cad2)
    iguales = cad1 == cad2
    iguales_sin_mayusculas = cad1.casefold() == cad2.casefold()
    return (misma_longitud, iguales, iguales_sin_mayusculas)


def contar_palabra(texto, palabra):
    """Cuenta cuántas veces aparece una palabra completa en un texto.

    Ignora mayúsculas y signos de puntuación. "sol" no cuenta
    dentro de "soleado". Si la palabra está vacía, devuelve 0.
    """
    palabra = palabra.strip().casefold()
    if not palabra:
        return 0
    patron = rf"(?<!\w){re.escape(palabra)}(?!\w)"
    return len(re.findall(patron, texto.casefold()))


def nombre_mayusculas(nombre):
    """Convierte un nombre completo a mayúsculas y quita espacios extra."""
    return " ".join(nombre.split()).upper()
