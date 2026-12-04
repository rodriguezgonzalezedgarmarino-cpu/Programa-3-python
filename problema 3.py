# Edgar Rodriguez
# Problema 3 

# Matriz de articulos
inventario = [
    ["001", "Teclado", 5, 10],
    ["002", "Mouse", 15, 10],
    ["003", "Monitor", 3, 8],
    ["004", "Audifonos", 10, 10],
    ["005", "Impresora", 2, 6]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados
print("INVENTARIO Y REABASTECIMIENTO")
print("-----------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "- Cantidad a pedir:", cantidad)