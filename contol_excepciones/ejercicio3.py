def entrada() -> int:
    try:
        numero:int = int(input("introduzca un numero: "))
        if numero < 0:
            print("Error: el numero no puede ser negativa.")
            return entrada()
        return numero
    except ValueError:
        print("Error: debe introducir un número valido.")
        return entrada()

def cuenta_atras(numero:int):
    lista_cuenta_atras = []
    for num in range(numero,-1,-1):
        lista_cuenta_atras.append(num)
    return lista_cuenta_atras

def salida(lista_cuenta_atras):
    print(lista_cuenta_atras)

def main():
    numero = entrada()
    lista_cuenta_atras = cuenta_atras(numero)
    salida(lista_cuenta_atras)

if __name__ == "__main__":
    main()