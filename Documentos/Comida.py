def sistema_pedidos():
    menu = {
        "1": {"nombre": "Pizza", "disponible": True, "precio": 12},
        "2": {"nombre": "Hamburguesa", "disponible": True, "precio": 9},
        "3": {"nombre": "Sushi", "disponible": False, "precio": 15},
        "4": {"nombre": "Ensalada", "disponible": True, "precio": 8}
    }

    print("\n=== MENÚ ===")
    for k, v in menu.items():
        disp = "(No disponible)" if not v["disponible"] else ""
        print(f"{k}. {v['nombre']} - ${v['precio']} {disp}")

    op = input("\nElige el número del plato: ")
    if op not in menu:
        return print("❌ Opción inválida.")

    plato = menu[op]
    if not plato["disponible"]:
        return print("⚠️ Plato no disponible. Intenta con otro.")

    if input(f"Confirmar pedido de {plato['nombre']} (${plato['precio']})? (s/n): ").lower() != "s":
        return print("Pedido cancelado.")

    while True:
        if input("¿Pago exitoso? (s/n): ").lower() == "s":
            print(f"👨‍🍳 Preparando {plato['nombre']}...")
            print("🚚 Entregando pedido... ✅ ¡Pedido entregado!")
            break
        elif input("¿Reintentar pago? (s/n): ").lower() != "s":
            print("❌ Pedido cancelado por fallo en el pago.")
            break

if __name__ == "__main__":
    sistema_pedidos()
