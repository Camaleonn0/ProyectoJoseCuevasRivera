import DAO

#guitarra = DAO.insertar_guitarra()

#Ejemplo
guitarra1 = {
    "marca": "Yamaha",
    "modelo": "Stratocaster"
}
guitarra2 = {
    "marca": "Gibson",
    "modelo": "Les Paul"
}

guitarras = [guitarra1, guitarra2]

for guita in guitarras:
    if guita["marca"] == "Gibson":
        print(guita)