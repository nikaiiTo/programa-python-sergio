# ---------------------------------------------------------
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
#
# Estudiante: Sergio Moreno
# Problema 3: Inventario y Reabastecimiento
# ---------------------------------------------------------

# Matriz de artículos
inventario = [
    ["A01", "Teclado", 5, 10],
    ["A02", "Mouse", 15, 10],
    ["A03", "Monitor", 3, 8],
    ["A04", "USB", 20, 15],
    ["A05", "Audifonos", 2, 6]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Título del programa
print("========================================")
print(" SISTEMA DE INVENTARIO Y REABASTECIMIENTO ")
print("========================================")
print("Estudiante: Sergio Moreno")
print("")

# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamado a la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("----------------------------------------")
    print("Código del artículo:", codigo)
    print("Nombre del artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)

print("----------------------------------------")
print("Fin del programa")