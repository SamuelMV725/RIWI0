# Club “Noche Estelar” — Acceso + validación documento

# Pedir edad
edad = int(input("Ingrese su edad: "))

# Validar edad
if edad < 0:
    print("❌ Error: la edad no puede ser negativa.")
elif edad < 18:
    print("🚫 Entrada denegada: debes ser mayor de edad.")
else:
    # Pedir si tiene documento
    tiene_documento = input("¿Tienes documento? (sí/no): ").lower()
    if tiene_documento == "sí" or tiene_documento == "si":
        print("✅ Acceso permitido. ¡Bienvenido al club!")
    else:
        print("⚠️ Debe presentar documento para poder entrar.")