import DAO

#guitarra = DAO.insertar_guitarra()

#Ejemplo
# guitarra1 = {
#     "marca": "Yamaha",
#     "modelo": "Stratocaster"
# }
# guitarra2 = {
#     "marca": "Gibson",
#     "modelo": "Les Paul"
# }


def menu():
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
guitarras = []
id = 1 #Clave unica autoincremental
num = 0
while num != 6:
    num = DAO.menu()
    if num == 1:
        print("Introduce guitarra a insertar")
        guitarra = DAO.insertarGuitarra(id)
        guitarras.append(guitarra)
        id+=1
    elif num == 2:
        DAO.buscar_guitarra(guitarras)
    elif num == 3:
        print("Introduce guitarra a modificar")
        guit = DAO.tryIntConvert("") #Función para forzar que se introduzca un int
        DAO.modificarGuitarra(guit, guitarras)
    elif num == 4:
        print("Introduce guitarra a borrar")
        guit = DAO.tryIntConvert("")
        DAO.borrarGuitarra(guit, guitarras)
    elif num == 5:
        DAO.mostrarTodas(guitarras)