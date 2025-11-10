# Tarifa de estacionamiento

# Pedir cantidad de horas
horas = float(input("Ingrese la cantidad de horas: "))

# Validar que no sea negativa
if horas < 0:
    print("❌ Error: las horas no pueden ser negativas.")
else:
    tarifa_por_hora = 2000
    multa = 0

    # Calcular multa si son exactamente 5 horas
    if horas == 5:
        multa = 5000

    # Calcular total
    total = horas * tarifa_por_hora + multa

    # Mostrar resultado
    print(f"💰 Total a pagar: ${total:,.0f}")
