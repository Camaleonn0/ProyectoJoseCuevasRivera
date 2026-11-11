def insertar_guitarra():
    guitarra = {}
    marca = input("Introduce marca: ")
    while not validarCadena(marca):
       marca = input("Introduce marca: ")
    guitarra["marca"] = marca

    modelo = input("Introduce modelo: ")
    while not validarCadena(modelo):
        modelo = input("Introduce model: ")
    guitarra["marca"] = modelo
    # mOk = False
    # while not mOk:
    #     if marca != None and not marca.isdigit():
    #         guitarra["marca"] = marca
    #         mOk = True
    #     else:
    #         print("La marca que has introducido no es correcta")
    #         marca = input("Introduce marca: ")
    return guitarra

def validarCadena(cadena):
    if cadena != None and not cadena.isdigit():
        return True
    else:
        print("Los caracteres no son correctos")
        return False     
