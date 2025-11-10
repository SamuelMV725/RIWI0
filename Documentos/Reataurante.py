# Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA

# Precio base del menú
precio_menu = 12000

# Preguntar si desea bebida
bebida = input("¿Desea agregar bebida por $3.000? (sí/no): ").lower()

# Determinar costo de la bebida
if bebida == "sí" or bebida == "si":
    precio_bebida = 3000
elif bebida == "no":
    precio_bebida = 0
else:
    print("⚠️ Opción no válida, se asume sin bebida.")
    precio_bebida = 0

# Calcular subtotal
subtotal = precio_menu + precio_bebida

# Calcular IVA (8%)
iva = subtotal * 0.08

# Total con IVA
total = subtotal + iva

# Mostrar resultados
print(f"🍛 Subtotal: ${subtotal:,.0f}")
print(f"🧾 IVA (8%): ${iva:,.0f}")
print(f"💵 Total a pagar (con IVA): ${total:,.0f}")
