
inventario = [
    ["A001", "Harina de Trigo", 15, 50],
    ["A002", "Azúcar Refinada", 60, 40],
    ["A003", "Esencia de Vainilla", 5, 12],
    ["A004", "Polvo de Hornear", 20, 20],
    ["A005", "Mantequilla", 8, 30]
]
 

def calcular_cantidad_a_pedir(stock_actual, minimo_requerido):
    # Si el Stock Actual es menor al Stock Mínimo
    if stock_actual < minimo_requerido:
        return minimo_requerido - stock_actual
    # Si el Stock Actual es suficiente (mayor o igual al Mínimo)
    else:
        return 0
 

print("-" * 45)
print(f"{'ARTÍCULO':<25} | {'CANTIDAD A PEDIR':<15}")
print("-" * 45)
 
for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    minimo_requerido = articulo[3]
    
    
    cantidad_exacta = calcular_cantidad_a_pedir(stock_actual, minimo_requerido)
    
    
    print(f"{nombre:<25} | {cantidad_exacta:<15}")
 
print("-" * 45)
