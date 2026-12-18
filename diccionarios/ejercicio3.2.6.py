def main():
    persona = {}
    dato = ""

    while dato != "fin":
        dato = input()
        if dato != "fin":
            valor = input()
            if dato == "edad":
                valor = int(valor)
            persona[dato] = valor
            print(f"\nDespués de añadir {dato}: {persona}")

    print(f"Ficha final: {persona}")

if __name__ == "__main__":
    main()
