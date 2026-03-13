horas = int(input("¿Cuántas horas estuvo el carro?: "))

if horas <= 1:
    total = 5000
else:
    horas_extras = horas - 1
    total = 5000 + (horas_extras * 3000)

print(f"El total a pagar es: ${total}")