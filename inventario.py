# ============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
# Estudiante: [Luis Miguel Muñoz Urrutia]
# ============================================================
# Descripción:
# El programa recorre una matriz de inventario y, para cada
# artículo, calcula la cantidad exacta que se debe pedir:
#   - Si el stock actual es menor que el stock mínimo,
#     se pide la diferencia (stock mínimo - stock actual).
#   - Si el stock actual es mayor o igual al mínimo, se pide 0.
# ============================================================

# Posición de cada dato dentro de una fila de la matriz
CODIGO = 0
NOMBRE = 1
STOCK_ACTUAL = 2
STOCK_MINIMO = 3

# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Resma papel carta", 3, 10],
    ["A002", "Tóner impresora", 5, 5],
    ["A003", "Carpeta AZ", 2, 8],
    ["A004", "Lapiceros", 40, 20],
    ["A005", "Grapadora", 1, 4],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(matriz):
    """Recorre la matriz y muestra la cantidad a pedir de cada artículo."""
    print("=" * 52)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Código':<8}{'Artículo':<22}{'Cantidad a pedir':>18}")
    print("-" * 52)

    total_unidades = 0
    articulos_a_pedir = 0

    for articulo in matriz:
        cantidad = calcular_cantidad_pedir(articulo[STOCK_ACTUAL],
                                           articulo[STOCK_MINIMO])
        print(f"{articulo[CODIGO]:<8}{articulo[NOMBRE]:<22}{cantidad:>18}")

        total_unidades = total_unidades + cantidad
        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1

    print("-" * 52)
    print(f"Artículos que se deben reabastecer: {articulos_a_pedir}")
    print(f"Total de unidades a pedir: {total_unidades}")
    print("=" * 52)


# Programa principal
mostrar_informe(inventario)
