def soma(a, b):
    return a + b

def multiplica(a, b):
    return a * b

def ler_matrizes_do_arquivo(caminho):
    with open(caminho, 'r') as arquivo:
        blocos = arquivo.read().strip().split('\n\n')
        matrizes = []
        for bloco in blocos:
            linhas = bloco.strip().split('\n')
            matriz = [list(map(int, linha.split())) for linha in linhas]
            matrizes.append(matriz)
        return matrizes

def matriz_quadrada(matriz):
    return all(len(linha) == len(matriz) for linha in matriz)

def multiplicar_matrizes(A, B):
    tamanho = len(A)
    resultado = [[0 for _ in range(tamanho)] for _ in range(tamanho)]
    
    print("Passo a passo da multiplicação:")
    for i in range(tamanho):
        for j in range(tamanho):
            soma_total = 0
            for k in range(tamanho):
                mult = multiplica(A[i][k], B[k][j])
                soma_total = soma(soma_total, mult)
                print(f"C[{i}][{j}] += A[{i}][{k}] * B[{k}][{j}] => {A[i][k]} * {B[k][j]} = {mult} => soma parcial = {soma_total}")
            resultado[i][j] = soma_total
    return resultado
