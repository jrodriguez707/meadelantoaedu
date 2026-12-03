DIVISAS: dict = {'Euro': '€', 'Dollar': '$', 'Yen': '¥'}

def main():

    moneda:str = input("Que divisa quieres: ")
    if moneda in DIVISAS:
        print(DIVISAS[moneda])
    else:
        print(f"Divisa no disponible: {moneda}")

if __name__ == "__main__":
    main()
"""
¿Por qué la divisa es una buena clave y el símbolo un buen valor?
¿Usarías divisas["Libra"] o divisas.get("Libra") en este programa? ¿Qué comportamiento necesita cada caso?
¿Qué harías si quisieras aceptar euro y Euro como la misma clave?
"""