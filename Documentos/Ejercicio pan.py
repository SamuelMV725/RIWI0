# Programa: Panadería de Don Pancho

precio_pan = 300  # Precio por unidad
cantidad = int(input("Ingrese la cantidad de panes que desea comprar: "))

if cantidad < 0:
    print("❌ Cantidad inválida.")
else:
    total = cantidad * precio_pan

    # Aplicar descuentos
    if cantidad > 50:
        descuento = 0.20
    elif cantidad > 20:
        descuento = 0.10
    else:
        descuento = 0

    total_final = total * (1 - descuento)

    print(f"\nPrecio unitario: ${precio_pan}")
    print(f"Cantidad comprada: {cantidad}")
    print(f"Descuento aplicado: {int(descuento * 100)}%")
    print(f"💰 Total a pagar: ${total_final:,.0f}")

