def entrada() -> int:
    try:
        edad:int = int(input("introduzca su edad: "))
        if edad < 0:
            print("Error: la edad no puede ser negativa.")
            return entrada()
        elif edad == 0:
            print("la edad no puede ser cero porque no ha cumplido años.")
            return entrada()
        return edad
    except ValueError:
        print("Error: debe introducir un número valido.")
        return entrada()

def crear_lista_anios(edad:int):
    edades:list = []
    for i in range(1,edad + 1):
        edades.append(i)
    return list(edades)

def salida(edades:list[int])-> None:
    print(edades)

def main():
    edad = entrada()
    edades = crear_lista_anios(edad)
    salida(edades)

if __name__ == "__main__":
    main()