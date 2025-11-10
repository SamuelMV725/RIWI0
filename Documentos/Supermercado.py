# Supermercado “AhorroMax” — Descuentos y envío

# Precio unitario
precio_unitario = 2000

# Pedir cantidad de productos
cantidad = int(input("Ingrese la cantidad de productos: "))

# Validar que la cantidad no sea negativa
if cantidad < 0:
    print("❌ Error: la cantidad no puede ser negativa.")
else:
    # Calcular subtotal
    subtotal = cantidad * precio_unitario

    # Aplicar descuentos
    if cantidad >= 30:
        descuento = subtotal * 0.15  # 15%
        print("🎉 Descuento del 15% aplicado por comprar 30 o más unidades.")
    elif cantidad >= 10:
        descuento = subtotal * 0.05  # 5%
        print("✅ Descuento del 5% aplicado por comprar 10 o más unidades.")
    else:
        descuento = 0
        print("ℹ️ No aplica descuento.")

    total_con_descuento = subtotal - descuento

    # Agregar envío si es necesario
    envio = 0
    if total_con_descuento < 50000:
        envio = 5000
        print("🚚 Se agrega costo de envío de $5.000 por total menor a $50.000.")

    # Calcular total final
    total_final = total_con_descuento + envio

    # Mostrar resultados
    print(f"\n🧾 Subtotal: ${subtotal:,.0f}")
    print(f"💸 Descuento aplicado: ${descuento:,.0f}")
    print(f"🚛 Envío: ${envio:,.0f}")
    print(f"💰 Total a pagar: ${total_final:,.0f}")