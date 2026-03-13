
servicios = ["masaje", "facial", "manicure"]

print("--- Bienvenida al Spa ---")
print("Servicios disponibles: Masaje, Facial, Manicure")

seleccion = input("¿Qué servicio desea contratar? ").lower()

if seleccion in servicios:
    print(f"¡Excelente elección! El servicio de {seleccion} está disponible.")
else:
    print("Lo sentimos, ese servicio no está disponible en nuestro catálogo.")