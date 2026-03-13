
total_recaudado = 0
c_basico = 0
c_premium = 0
c_familiar = 0

print("--- Registro Club Recreativo ---")

while True:
    nombre = input("\nNombre del socio (o 'fin' para terminar): ")
    if nombre.lower() == 'fin':
        break
    
    edad = int(input(f"Edad de {nombre}: "))
    
    if edad < 18:
        print(">> Registro juvenil")
    elif edad >= 60:
        print(">> Beneficio senior")
    
    print("Planes: 1-Básico, 2-Premium, 3-Familiar")
    opcion = input("Seleccione el tipo de plan: ")

    if opcion == "1":
        total_recaudado += 50000
        c_basico += 1
    elif opcion == "2":
        total_recaudado += 90000
        c_premium += 1
    elif opcion == "3":
        total_recaudado += 130000
        c_familiar += 1
    else:
        print("Opción no válida, registro omitido.")

conteos = {"Básico": c_basico, "Premium": c_premium, "Familiar": c_familiar}
plan_mas_vendido = max(conteos, key=conteos.get)

print("\n" + "="*30)
print("REPORTE FINAL")
print(f"Total recaudado: ${total_recaudado}")
print(f"Personas en Básico: {c_basico}")
print(f"Personas en Premium: {c_premium}")
print(f"Personas en Familiar: {c_familiar}")
print(f"El plan más vendido fue: {plan_mas_vendido}")
print("="*30)