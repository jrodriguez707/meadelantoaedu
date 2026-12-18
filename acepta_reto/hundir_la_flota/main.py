caso = {
    "numero_barcos" : 2,
    "tamanio_barcos" : [2, 3],
    "tamanio_tablero" : 6,
    "tablero" : [
        [0, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0]
    ]
}
def entrada():
    ...

def validar_tablero(caso_de_juego:dict):
    numero_barcos = caso_de_juego["numero_barcos"]
    tamanio_barcos = caso_de_juego["tamanio_barcos"]
    tamanio_tablero = caso_de_juego["tamanio_tablero"]
    tablero = caso_de_juego["tablero"]


    def buscar_barcos(numero_barcos, tablero):
        barcos = []
        for indice_i, linea in enumerate(tablero):

            for indice_j, columna in enumerate(linea):
                if columna == 1:
                    barcos.append((indice_i, indice_j))

        barcos_separados = []
        for barco in range(numero_barcos):
            barcos_separados.append([])

        i_2 = 0
        j_2 = 0
        contador_barcos = -1
        for coordenadas in barcos:
            print (coordenadas)
            for i, j in barcos:
                if i == i_2 or j == j_2:
                    barcos_separados[contador_barcos].append(coordenadas)
                    i_2, j_2 = i, j
                else:
                    i_2, j_2 = i, j
                    contador_barcos += 1
        return barcos_separados





    barcos = buscar_barcos(numero_barcos, tablero)
    return barcos





def main():
    barcos = validar_tablero(caso)
    print (barcos)


if __name__ == "__main__":
    main()