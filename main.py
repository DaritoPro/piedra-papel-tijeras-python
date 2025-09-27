import random

choose_flag = True

while choose_flag:
    jugador_eleccion = input("Es tu turno!, escoge entre Piedra 🪨, Papel 📄, Tijera ✂️, Lagarto 🦎 o Spock 🖖  >").lower().strip()

    if jugador_eleccion == "piedra" or jugador_eleccion == "🪨":
        print("Escogiste Piedra 🪨")
        eleccion = "🪨"
        choose_flag = False
    
    elif jugador_eleccion == "papel" or jugador_eleccion == "📄":
        print("Escogiste Papel 📄")
        eleccion = "📄"
        choose_flag = False
    
    elif jugador_eleccion in ["tijera", "tijeras", "✂️"]:
        print("Elegiste Tijera ✂️")
        eleccion = "✂️"
        choose_flag = False
    
    elif jugador_eleccion == "lagarto" or jugador_eleccion == "🦎":
        print("Elegiste Lagarto 🦎")
        eleccion = "🦎"
        choose_flag = False
    
    elif jugador_eleccion == "spock" or jugador_eleccion == "🖖":
        print("Elegiste Spock 🖖")
        eleccion = "🖖"
        choose_flag = False

    else:
        print("Debes escoger solo una opción entre Piedra 🪨, Papel 📄, Tijera ✂️, Lagarto 🦎 o Spock 🖖")

bot_eleccion = random.choice(["🪨", "📄", "✂️", "🦎", "🖖"])

print(f"Combate!: {eleccion} vs {bot_eleccion}")

if bot_eleccion == eleccion:
    print("Empate")

elif bot_eleccion == "📄" and eleccion == "🪨":
    print("Gana el bot")
elif bot_eleccion == "📄" and eleccion == "🖖":
    print("Gana el bot")

elif bot_eleccion == "📄" and eleccion == "✂️":
    print("Ganaste!")
elif bot_eleccion == "📄" and eleccion == "🦎":
    print("Ganaste!")

elif bot_eleccion == "🪨" and eleccion == "✂️":
    print("Gana el bot")
elif bot_eleccion == "🪨" and eleccion == "🦎":
    print("Gana el bot")

elif bot_eleccion == "🪨" and eleccion == "📄":
    print("Ganaste!")
elif bot_eleccion == "🪨" and eleccion == "🖖":
    print("Ganaste!")

elif bot_eleccion == "✂️" and eleccion == "📄":
    print("Gana el bot")
elif bot_eleccion == "✂️" and eleccion == "🦎":
    print("Gana el bot")

elif bot_eleccion == "✂️" and eleccion == "🪨":
    print("Ganaste!")
elif bot_eleccion == "✂️" and eleccion == "🖖":
    print("Ganaste!")

elif bot_eleccion == "🦎" and eleccion == "📄":
    print("Gana el bot")
elif bot_eleccion == "🦎" and eleccion == "🖖":
    print("Gana el bot")

elif bot_eleccion == "🦎" and eleccion == "✂️":
    print("Ganaste!")
elif bot_eleccion == "🦎" and eleccion == "🪨":
    print("Ganaste!")

elif bot_eleccion == "🖖" and eleccion == "✂️":
    print("Gana el bot")
elif bot_eleccion == "🖖" and eleccion == "🪨":
    print("Gana el bot")

elif bot_eleccion == "🖖" and eleccion == "📄":
    print("Ganaste!")
elif bot_eleccion == "🖖" and eleccion == "🦎":
    print("Ganaste!")