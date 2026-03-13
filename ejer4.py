edad = int(input("por favor, ingrese su edad: "))

if edad < 12:
    precio = 8000
    categoria = "niño"
elif 12 < edad <= 59:
    precio = 12000
    categoria = "adulto"
else:
    precio = 9000
    categoria = "adulto mayor"

print(f"categoria: {categoria}")
print(f"en total por pagar es: {precio}")

