"""Escribe un bucle while que comience con el último carácter en la cadena y
haga un recorrido hacia atrás hasta el primer carácter en la cadena,
imprimiendo cada letra en una línea independiente."""

def entrada() -> str:
    cadena:str = input("introduce una cadena: ")
    return cadena

def salida(cadena:str) -> None:
    indice:int = len(cadena)

    while indice != 0:
        print(f"{cadena[indice - 1]}")
        indice = indice - 1

def main():
    cadena = entrada()
    salida(cadena)

if __name__ == "__main__":
    main()