def main():
    frutas = {"platano": 1.35, "manzana": 0.80, "pera": 0.85, "naranja":0.70}

    fruta = input().strip().lower()
    kilos = float(input())

    precio = frutas.get(fruta)

    precio_final = precio * kilos

    print(f"{kilos} kg de {fruta}: {precio_final:.2f} €")

if __name__ == "__main__":
    main()

"""
¿Qué representa la clave del diccionario y por qué no necesitas buscar la manzana recorriendo una lista?
¿Qué diferencia habría entre consultar con get() y comprobar antes con in?
¿Dónde validarías la cantidad para evitar que un error de entrada modifique el cálculo?
"""