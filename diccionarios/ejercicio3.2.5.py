def main():
    notas = {'Matemáticas': 6, 'Física': 4, 'Química': 5}
    nota_total = sum(notas.values())

    for nombre, nota in sorted(notas.items()):
        print(f"{nombre} tiene {nota} créditos")


    print(f"Total de creditos: {nota_total}")

if __name__ == "__main__":
    main()