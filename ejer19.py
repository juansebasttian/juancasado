
agotados = 0
bajo_stock = 0
normal = 0

print("--- REGISTRO DE INVENTARIO (10 PRODUCTOS) ---")

for i in range(1, 11):
    print(f"\nProducto nro {i}:")
    nombre = input("Nombre del producto: ")
    
    try:
        cantidad = int(input(f"Cantidad disponible de {nombre}: "))
        
        if cantidad == 0:
            print("Estado: AGOTADO")
            agotados += 1
        elif 1 <= cantidad <= 5:
            print("Estado: STOCK BAJO")
            bajo_stock += 1
        else:
            print("Estado: STOCK NORMAL")
            normal += 1
            
    except ValueError:
        print("Error: Por favor, ingresa un número válido.")

print("\n" + "="*30)
print("REPORTE CRÍTICO DE INVENTARIO")
print("="*30)
print(f"Agotados:      {agotados}")
print(f"Stock Bajo:    {bajo_stock}")
print(f"Stock Normal:  {normal}")
print("="*30)