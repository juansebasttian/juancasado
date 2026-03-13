print("Bienvenidos a nuestra tienda de mascota")

mascota = input("por favor, ingrese el tipo de mascota ( perro, gato, conejo): ")

if mascota == "perro":
    print("te recomiendo: alimentos para perros para que crescan fuerte.")
elif mascota == "gato":
    print("te recomiendo: pescado y huesos de pescado para que su piel este saludable.")
elif mascota == "conejo":
    print("te recomiendo: zanahorias para que no tenga disficultades.")
else:
    print("lo sentimos, ahorita no tenemos informacion sobre la mascota.")
    