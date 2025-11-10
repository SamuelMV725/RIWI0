# Cine “La Estrella” — Tarifas por edad

# Pedir la edad al usuario
edad = int(input("Ingrese su edad: "))

# Verificar que la edad sea válida
if edad < 0:
    print("❌ Error: la edad no puede ser negativa.")
elif edad < 5:
    print("🎟️ Entrada gratis.")
elif edad <= 11:
    print("💰 El precio de la entrada es $5.000.")
elif edad <= 59:
    print("💰 El precio de la entrada es $8.000.")
else:  # edad >= 60
    print("🎉 Descuento adulto mayor: el precio es $4.000.")
