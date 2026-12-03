# ========================================
#  Valentina Polania Alarcón
# Grupo: 213022_835
# Programa: Ingenieria multimedia
# Código Fuente: Autoría propia
# ======================================== 

# R1: Matriz con mínimo 5 artículos
articulos_inventario = [ 
["V1","balones", 50, 100],
["V2","muñecas", 70, 80],
["V3","canicas", 20, 60],
["V4","peluches", 140, 100],
["V5","libros", 120, 200],
]

# R2: Tomar cada fila y extraer datos
def cantidad_articulos_a_pedir(articulos_inventario):
    resultados = []

    for articulo in articulos_inventario:
        nombre_articulo = articulo [1]
        stock_actual = articulo [2]
        stock_minimo = articulo [3]

        # R3: Restar stock mínimo menos stock actual 
        resta = stock_minimo - stock_actual

        # R4: Evaluar si es mayor que 0
        if resta > 0:
            cantidad_a_pedir = resta 
        else:
            cantidad_a_pedir = 0

        resultados.append([nombre_articulo, cantidad_a_pedir])

    return resultados


resultado = cantidad_articulos_a_pedir(articulos_inventario)

 # R5: Mostrar artículo y cantidad final a pedir
    
print("Cantidad de articulos a pedir:") 
print("-------------------")   
for articulo in resultado:
     print(f"{articulo[0]} = {articulo[1]}")
