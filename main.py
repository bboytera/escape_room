from habitacion import Habitacion

print("=== ESCAPE ROOM ===")
print("Te encuentras en una casa maldita debes de escapar de ahi")

sala = Habitacion(
    "Sala", "Un siellon viejo y un reloj viejo que no deja de sonar")
cocina = Habitacion(
    "Cocina", "Una cocina vieja con un olor extraño y un refrijerador viejo que no deja de sonar")

sala.describir()
cocina.describir()
