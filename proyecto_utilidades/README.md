# Módulo de utilidades

Proyecto en Python que usa la biblioteca estándar (`datetime`, `calendar`
y `re`) en un módulo propio.

## Archivos

- `utilidades.py`: módulo con las funciones.
- `main.py`: programa principal que importa y usa el módulo.
- `README.md`: esta documentación.

## Funciones

| Función | Qué hace |
| --- | --- |
| `fecha_semana_despues(fecha_str)` | Devuelve la fecha una semana después. |
| `fecha_mes_antes(fecha_str)` | Devuelve la fecha un mes antes. |
| `comparar_cadenas(cad1, cad2)` | Devuelve tres booleanos: misma longitud, iguales, iguales sin mayúsculas. |
| `contar_palabra(texto, palabra)` | Cuenta una palabra en un texto, ignorando mayúsculas. |
| `nombre_mayusculas(nombre)` | Convierte un nombre completo a mayúsculas. |

## Cómo ejecutarlo

Se necesita Python 3. Desde la carpeta `proyecto_utilidades`:

```
python main.py
```

Las fechas se escriben como `YYYY-MM-DD`. Escribe `salir` para terminar.

## Autor

Andrés Pérez Hernández (C25153088), Fundamentos de Programación.
