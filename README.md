# Fase 5 – Evaluación Final POA · Problema 3: Reabastecimiento de inventario

**Curso:** Fundamentos de Programación (213022) – UNAD  
**Estudiante:** [Luis Miguel Muñoz Urrutia]

## Descripción

Programa en Python que recorre una matriz de inventario y determina la cantidad exacta que se debe pedir de cada artículo.

Cada fila de la matriz tiene el formato `[Código, Nombre, Stock actual, Stock mínimo]`.

- Si el stock actual es menor que el stock mínimo, se pide `stock mínimo − stock actual`.
- Si el stock actual es mayor o igual al stock mínimo, se pide `0`.

## Estructura

| Elemento | Uso |
|---|---|
| `calcular_cantidad_pedir(stock_actual, stock_minimo)` | Función con `if / else` que retorna la cantidad a pedir |
| `mostrar_informe(matriz)` | Función con un ciclo `for` que recorre la matriz e imprime el informe |
| `inventario` | Matriz con 5 artículos de ejemplo |

## Cómo ejecutarlo

```bash
python inventario.py
```

## Salida

```
====================================================
      INFORME DE REABASTECIMIENTO DE INVENTARIO
====================================================
Código  Artículo                Cantidad a pedir
----------------------------------------------------
A001    Resma papel carta                      7
A002    Tóner impresora                        0
A003    Carpeta AZ                             6
A004    Lapiceros                              0
A005    Grapadora                              3
----------------------------------------------------
Artículos que se deben reabastecer: 3
Total de unidades a pedir: 16
====================================================
```
