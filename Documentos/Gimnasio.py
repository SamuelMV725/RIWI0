# Gimnasio “Solo Leveling Fit” — Motivación + Bono

# Pedir cuántos días entrenó esta semana
dias = int(input("¿Cuántos días entrenaste esta semana? "))

# Evaluar y mostrar el mensaje correspondiente
if dias < 0:
    print("❌ Error: el número de días no puede ser negativo.")
elif dias >= 4:
    print("🏋️‍♂️ ¡Excelente disciplina! 💪")
    print("🎁 Has ganado 1 punto de energía.")
elif dias >= 2:
    print("🙂 Bien, pero puedes dar más.")
else:  # 0 o 1 día
    print("😅 No aflojes, ¡tú puedes mejorar!")
