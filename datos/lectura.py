

try:
    with open('producto.txt', 'r') as archivo:
       lineas = archivo.readlines()
    for linea in lineas:
        print(linea)
except Exception as e:
    print(e)