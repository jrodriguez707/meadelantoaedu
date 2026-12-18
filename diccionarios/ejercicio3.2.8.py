def main():
    diccionario = {}
    lista_diccionario = input().split(",")
    for elemento_lista in lista_diccionario:
        clave, valor = elemento_lista.split(":")
        diccionario[clave] = valor

    frase_partes = input().split()

    frase_traducida = []
    for palabra in frase_partes:
        palabra_traducida = diccionario.get(palabra , palabra)
        frase_traducida.append(palabra_traducida)




    print(f"Traduccion: {' '.join(frase_traducida)}")

if __name__ == "__main__":
    main()