
from dominio.producto_digital import ProductoDigital
from dominio.producto import Producto

arroz = Producto(codigo='A001', nombre='Arroz 2Kg.', precio=2.10, stock=10, costo=1.9)
retiro = ProductoDigital(nombre='Retiro Banco del Barrio',
                             codigo='PD001', precio=1,
                             url='http://www.bg.com')
archivo = None
try:
    with open('producto.txt', 'a+') as archivo:
        archivo.write(arroz.__str__())
        archivo.write(retiro.__str__())
except Exception as e:
    # print(e)
    print(f'Error al guardar el archivo.')
else:
    print(f'Guardado correctamente.')
finally:
    if archivo:
        archivo.close()


# with open('producto.txt', 'a+') as archivo:
#     archivo.write(arroz.__str__())
#     archivo.write(retiro.__str__())
