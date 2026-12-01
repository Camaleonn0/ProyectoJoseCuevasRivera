def menu():
    """Menu que devuelve un numero para saber que acción se debe realizar"""
    action = ""
    while not isinstance(action, int):
        print("1. Añadir Guitarras")
        print("2. Buscar Guitarras")
        print("3. Modificar Guitarras")
        print("4. Eliminar Guitarras")
        print("5. Mostrar Todas las Guitarras")
        print("6. Salir")
        try:
            action = int(input(""))
        except ValueError:
            print("Debes insertar valores entre 1 y 6")
        else:
            if action > 0 and action <= 6:
                return action
            else:
                action = ""
                print("Debes insertar valores entre 1 y 6")

def insertarGuitarra(id):
    """Funcion para insetar una guitarra, 
    se le pasa un id que viene del codigo principal
    y finalmente devuelve una guitarra que se añadira en una lista
    en el codigo principal"""
    guitarra = {}
    guitarra["ID"] = id
    marca = input("Introduce marca: ")
    while not validarCadena(marca): #Se comprueba si la cadena introducida es correcta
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

# Función para reconocer que la cadena sea correcta
def validarCadena(cadena):
    """A esta función se le pasa una cadena de texto para comprobar que sea string
    utilizado como condición para bucles while"""
    if cadena != None and not cadena.isdigit():
        return True
    else:
        print("Los caracteres no son correctos")
        return False

#Función para convertir String a int forzando a que se inserte un numero finalmente
def tryIntConvert(num):
    """Esta función crea un bucle a partir de un supuesto numero,"""
    while not isinstance(num, int):
        try:
            num = int(input(""))
        except ValueError:
            print("Debes insertar numero")
        else:
            return num

def printGuitarra(guitarra):
    """Función que muestra una guitarra"""
    print("")
    print("ID: ", guitarra["ID"], " Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
    print("--------------")
        
def buscar_guitarra(guitarras):
    """Función que busca guitarras para mostrarla"""

    #Se comprueba que la lista de guitarras tenga contenido para sabes si podemos buscar algo o no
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
        # Dependiendo del numero que se le pase permitira al usuario un modo de busqueda u otro
        if num == 1:
            print("Introduce ID")
            search = tryIntConvert("") # Aseguramos que lo que se pase es un numero
            for guitarra in guitarras:
                if guitarra["ID"] == search:
                    printGuitarra(guitarra)
        elif num == 2:
            print("Introduce Marca")
            search = input("")
            for guitarra in guitarras:
                if guitarra["marca"] == search:
                    printGuitarra(guitarra)
        elif num == 3:
            print("Introduce Modelo")
            search = input("")
            for guitarra in guitarras:
                if guitarra["modelo"] == search:
                   printGuitarra(guitarra)
        elif num == 4:
            print("Introduce Marca y Modelo")
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            for guitarra in guitarras:
                if guitarra["marca"] == marca and guitarra["modelo"] == modelo:
                   printGuitarra(guitarra)
    else:
        print("No hay guitarras para buscar")

def mostrarTodas(guitarras):
    """Función que muestra todas la guitarras"""
    for guitarra in guitarras:
       printGuitarra(guitarra)

def modificarGuitarra(id, guitarras):
    """Función para modficar guitarra"""
    if len(guitarras)!=0:
        for guitarra in guitarras:
            if guitarra["ID"] == id:
                print("-- Guitarra a Modificar --")
                print("Marca: ", guitarra["marca"], " Modelo: ", guitarra["modelo"])
                print("---")
                print("Marca nueva: ")
                marca = input("")
                print("Modelo nuevo: ")
                modelo = input("")

                guitarra["marca"] = marca
                guitarra["modelo"] = modelo
                
    else:
        print("No hay guitarras para buscar")

def borrarGuitarra(id, guitarras):
    """Función para borrar guitarra"""
    if len(guitarras)!=0:
        for guitarra in guitarras:
            if guitarra["ID"] == id:
                guitarras.remove(guitarra)
                break
                
    else:
        print("No hay guitarras para buscar")