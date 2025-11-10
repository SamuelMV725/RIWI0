# Heladería “Frosty” — Sabor y topping

# Pedir el sabor al usuario
sabor = input("Ingrese el sabor (chocolate / vainilla): ").lower()

# Definir precios base
precio = 0

if sabor == "chocolate":
    precio = 4000
elif sabor == "vainilla":
    precio = 3500
else:
    print("❌ Sabor no disponible.")
    exit()  # termina el programa si el sabor no existe

# Preguntar si desea topping
topping = input("¿Desea topping por $1.000 adicionales? (sí/no): ").lower()

# Calcular total
if topping == "sí" or topping == "si":
    precio += 1000

# Mostrar resultado
print(f"🍨 Total a pagar: ${precio:,}")
