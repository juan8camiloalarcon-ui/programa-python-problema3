# Matriz del inventario
inventario = [
    [101, "Laptop", 5, 10],
    [102, "Mouse", 20, 15],
    [103, "Teclado", 8, 12],
    [104, "Monitor", 3, 7],
    [105, "Impresora", 6, 6]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Lista de los pedidos
print("LISTA DE PEDIDOS:\n")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    if cantidad_pedir > 0:
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")