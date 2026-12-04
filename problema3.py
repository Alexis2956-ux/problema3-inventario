
# Problema 3 - Control de inventario

# Funcion para calcular cuantos articulos hacen falta
def calcular_stock(actual, minimo):

    if actual < minimo:
        cantidad = minimo - actual
    else:
        cantidad = 0

    return cantidad


# Funcion para mostrar los resultados
def mostrar_resultados(inventario):

    print("\n------ INVENTARIO ------")

    for articulo in inventario:

        nombre = articulo[1]
        actual = articulo[2]
        minimo = articulo[3]

        cantidad = calcular_stock(actual, minimo)

        print("\nArticulo:", nombre)
        print("Cantidad que se debe pedir:", cantidad)

    print("\nTotal de articulos:", len(inventario))
    print("Fin del programa")


# Lista para guardar los articulos
inventario = []

# Ingresar los datos de 5 articulos
for i in range(5):

    print("\nArticulo", i + 1)

    codigo = input("Codigo: ")
    nombre = input("Nombre: ")

    while True:
        try:
            actual = int(input("Stock actual: "))

            if actual < 0:
                print("El valor no puede ser negativo")
                continue

            break

        except ValueError:
            print("Ingrese un numero valido")

    while True:
        try:
            minimo = int(input("Stock minimo: "))

            if minimo < 0:
                print("El valor no puede ser negativo")
                continue

            break

        except ValueError:
            print("Ingrese un numero valido")

    # Guardar los datos
    inventario.append([codigo, nombre, actual, minimo])


# Mostrar el inventario
mostrar_resultados(inventario)
