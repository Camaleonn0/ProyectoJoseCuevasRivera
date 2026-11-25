def insertarGuitarra(id):
    guitarra = {}
    guitarra["ID"] = id
    marca = input("Introduce marca: ")
    while not validarCadena(marca): #Se comprueba si la cadena es correcta
       marca = input("Introduce marca: ")
    guitarra["marca"] = marca

    modelo = input("Introduce modelo: ")
    while not validarCadena(modelo):
        modelo = input("Introduce modelo: ")
    guitarra["modelo"] = modelo
    # mOk = False
    # while not mOk:
    #     if marca != None and not marca.isdigit():
    #         guitarra["marca"] = marca
    #         mOk = True
    #     else:
    #         print("La marca que has introducido no es correcta")
    #         marca = input("Introduce marca: ")
    return guitarra

# Metodo para reconocer que la cadena sea correcta
def validarCadena(cadena):
    if cadena != None and not cadena.isdigit():
        return True
    else:
        print("Los caracteres no son correctos")
        return False  
def tryIntConvert(num):
    while not isinstance(num, int):
        try:
            num = int(input(""))
        except ValueError:
            print("Debes insertar numero")
        else:
            return num
    
        
def buscar_guitarra(guitarras):
    
    if len(guitarras)!=0:
        print("")
        print("--- Elige como quieres buscar ---")
        print("    1. ID")
        print("    2. Marca")
        print("    3. Modelo")
        print("    4. Marca & Modelo")
        print("---------------------------------")
        print("")
        num = tryIntConvert("")
        if num == 1:
            print("Introduce ID")
            search = tryIntConvert("")
            for guitarra in guitarras:
                if guitarra["ID"] == search:
                    print("")
                    print("ID: ", guitarra["ID"], " Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
                    print("--------------")
        elif num == 2:
            print("Introduce Marca")
            search = input("")
            for guitarra in guitarras:
                if guitarra["marca"] == search:
                    
                    print("ID: ", guitarra["ID"], " Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
                    print("--------------")
        elif num == 3:
            print("Introduce Modelo")
            search = input("")
            for guitarra in guitarras:
                if guitarra["modelo"] == search:
                    
                    print("ID: " , guitarra["ID"], " Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
                    print("--------------")
        elif num == 4:
            print("Introduce Marca y Modelo")
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            for guitarra in guitarras:
                if guitarra["marca"] == marca and guitarra["modelo"] == modelo:
                    
                    print("ID: " , guitarra["ID"], " Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
                    print("--------------")
    else:
        print("No hay guitarras para buscar")


