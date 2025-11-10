# Librería “El Saber” — Descuento estudiante + cupón

# Precio base
precio_libro = 25000

# Preguntar si es estudiante
es_estudiante = input("¿Eres estudiante? (sí/no): ").lower()

# Variable para el total
total = precio_libro

# Aplicar descuento si es estudiante
if es_estudiante == "sí" or es_estudiante == "si":
    total *= 0.85  # 15% de descuento
    # Preguntar por el cupón
    cupon = input("¿Tienes un cupón? Ingresa el código (o presiona Enter si no tienes): ").upper()
    if cupon == "LIBRO10":
        total *= 0.90  # 10% adicional sobre el valor ya descontado
        print("✅ Cupón LIBRO10 aplicado (10% adicional).")
    elif cupon != "":
        print("⚠️ Cupón no válido, se ignora.")
else:
    print("ℹ️ No aplica descuento ni cupón para no estudiantes.")

# Mostrar total final
print(f"💵 Total a pagar: ${total:,.0f}")
