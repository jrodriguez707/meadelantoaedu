def main():
    cesta = {}
    articulo = ""

    while articulo != "fin":
        articulo = input()
        if articulo != "fin":
            precio = float(input())
            cesta[articulo] = precio
    print("Lista de la compra:")
    for articulo, precio in cesta.items():
        print(f"{articulo}, {precio} €")
    print(f"Total: {sum(cesta.values())} €")

if __name__ == "__main__":
    main()