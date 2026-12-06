# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

Autor: Pablo Andres Vargas Velez
Grupo: 213022_560

Descripción:
    Programa que recibe una matriz de inventario con el formato
    [Código, Nombre, Stock actual, Stock mínimo requerido] y determina
    la cantidad exacta que se debe pedir de cada artículo.

Regla de negocio:
    - Si stock actual < stock mínimo  ->  cantidad a pedir = stock mínimo - stock actual
    - Si stock actual >= stock mínimo ->  cantidad a pedir = 0
"""

# ----------------------------------------------------------------------
# 1. MATRIZ DE INVENTARIO
# Cada fila es un artículo: [Código, Nombre, Stock actual, Stock mínimo]
# ----------------------------------------------------------------------
inventario = [
    ["ART-001", "Cuaderno profesional", 25, 40],      # stock < mínimo
    ["ART-002", "Bolígrafo azul", 150, 100],          # stock > mínimo
    ["ART-003", "Resma de papel carta", 8, 20],       # stock < mínimo
    ["ART-004", "Marcador permanente", 30, 30],       # stock = mínimo
    ["ART-005", "Carpeta legajadora", 12, 25],        # stock < mínimo
    ["ART-006", "Cinta adhesiva", 5, 15],             # stock < mínimo
    ["ART-007", "Calculadora científica", 4, 3],      # stock > mínimo
]


# ----------------------------------------------------------------------
# 2. MÓDULOS (FUNCIONES)
# ----------------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def procesar_inventario(matriz):
    """
    Recorre la matriz de inventario y devuelve una lista de tuplas
    con el formato (nombre, cantidad a pedir).
    Si una fila tiene datos inválidos, la omite y muestra un aviso.
    """
    resultado = []

    for fila in matriz:
        try:
            nombre = fila[1]
            stock_actual = int(fila[2])
            stock_minimo = int(fila[3])

            if stock_actual < 0 or stock_minimo < 0:
                print("Aviso: el artículo", nombre, "tiene valores negativos. Se omite.")
                continue

            cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
            resultado.append((nombre, cantidad))

        except IndexError:
            print("Aviso: una fila está incompleta y se omite:", fila)
        except (ValueError, TypeError):
            print("Aviso: una fila tiene stock no numérico y se omite:", fila)

    return resultado


def mostrar_resultados(lista_pedidos):
    """Muestra el nombre de cada artículo y la cantidad a solicitar."""
    print("=" * 50)
    print("  REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'Artículo':<30}{'Cantidad a pedir':>18}")
    print("-" * 50)

    total_a_reabastecer = 0
    for nombre, cantidad in lista_pedidos:
        print(f"{nombre:<30}{cantidad:>18}")
        if cantidad > 0:
            total_a_reabastecer = total_a_reabastecer + 1

    print("-" * 50)
    print("Artículos analizados:", len(lista_pedidos))
    print("Artículos que requieren reabastecimiento:", total_a_reabastecer)


# ----------------------------------------------------------------------
# 3. PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
def main():
    pedidos = procesar_inventario(inventario)
    mostrar_resultados(pedidos)


main()
