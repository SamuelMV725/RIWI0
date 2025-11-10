# Empresa “TecnoPlus” — Evaluación compuesta

# Pedir las dos notas
tecnica = float(input("Ingrese la nota de la prueba técnica (0.0 - 5.0): "))
logica = float(input("Ingrese la nota de la prueba lógica (0.0 - 5.0): "))

# Validar rango de las notas
if not (0.0 <= tecnica <= 5.0) or not (0.0 <= logica <= 5.0):
    print("❌ Error: las notas deben estar entre 0.0 y 5.0.")
else:
    # Calcular nota final ponderada
    nota_final = (tecnica * 0.7) + (logica * 0.3)

    # Mostrar resultado
    print(f"\n🧮 Nota final: {nota_final:.2f}")

    # Evaluar el resultado
    if nota_final >= 3.0:
        print("✅ Resultado: Aprobado")
    elif nota_final >= 2.0:
        print("⚠️ Resultado: Revisión")
    else:
        print("❌ Resultado: Reprobado")
