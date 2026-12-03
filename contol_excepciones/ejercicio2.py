def entrada() -> int:
    try:
        numero:int = int(input("introduzca un numero: "))
        if numero <= 0:
            print("Error: el numero no puede ser negativa.")
            return entrada()
        return numero
    except ValueError:
        print("Error: debe introducir un número valido.")
        return entrada()

def numeros_impares(numero:int):
    lista_numeros_impares:list = []
    for num in range (1, numero + 1):
        if num % 2:
            lista_numeros_impares.append(num)
    return lista_numeros_impares

def salida(lista_numeros_impares):
    print(lista_numeros_impares)

def main():
    numero = entrada()
    lista_numeros_impares = numeros_impares(numero)
    salida(lista_numeros_impares)

if __name__ == "__main__":
    main()

