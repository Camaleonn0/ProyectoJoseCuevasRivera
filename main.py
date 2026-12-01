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