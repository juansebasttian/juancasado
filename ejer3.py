# 1. Definimos los precios de los productos
PRECIO_CAFE = 4000
PRECIO_TE = 3500
PRECIO_JUGO = 5000

# 2. Solicitamos la elección del usuario
print("--- BIENVENIDO A LA CAFETERÍA ---")
print("Menú: café, té, jugo")
bebida = input("¿Qué bebida desea comprar?: ").lower().strip()

# 3. Solicitamos la cantidad
cantidad = int(input(f"¿Cuántas unidades de {bebida} desea?: "))

total = 0

if bebida == "café" or bebida == "cafe":
    total = cantidad * PRECIO_CAFE
elif bebida == "té" or bebida == "te":
    total = cantidad * PRECIO_TE
elif bebida == "jugo":
    total = cantidad * PRECIO_JUGO
else:
    print("Lo sentimos, esa bebida no está en el menú.")
    
if total > 0:
    print(f"\nUsted compró {cantidad} {bebida}(s).")
    print(f"El total a pagar es: ${total}")