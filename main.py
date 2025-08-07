from matrix_operations import ler_matrizes_do_arquivo, matriz_quadrada, multiplicar_matrizes

def mostrar_matriz(nome, matriz):
    print(f"\nMatriz {nome}:")
    for linha in matriz:
        print(" ".join(map(str, linha)))

def main():
    caminho_arquivo = 'matrix.txt'
    matrizes = ler_matrizes_do_arquivo(caminho_arquivo)

    if len(matrizes) != 2:
        print("Erro: o arquivo deve conter exatamente duas matrizes.")
        return

    A, B = matrizes

    if not (matriz_quadrada(A) and matriz_quadrada(B)):
        print("Erro: uma ou ambas as matrizes não são quadradas.")
        return

    if len(A) != len(B):
        print("Erro: as matrizes devem ter o mesmo tamanho para multiplicação.")
        return

    mostrar_matriz("A", A)
    mostrar_matriz("B", B)

    resultado = multiplicar_matrizes(A, B)
    mostrar_matriz("Resultado", resultado)

if __name__ == "__main__":
    main()
    