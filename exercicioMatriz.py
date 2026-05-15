#Exercicio 1

matriz = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25]
]

for linha in range(5):
    for coluna in range(5):
        if linha == coluna:
            matriz[linha][coluna] = 1
        else:
            matriz[linha][coluna] = 0

for linha in range(5):
    print(matriz[linha])

#Exercicio 2
matriz = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]
for linha in range(4):
    print(matriz[linha])
print(f"O maior valor é: {matriz [3][3]}")


#Exercicio 3
matriz = []
maior = 0
maiorMatricula = 0
for i in range(5):
    linha = []

    matricula = int(input("Digite o numero da sua matricula: "))
    mediaProvas = float(input("Digite a media das suas provas: "))
    mediaTrabalhos = float(input("Digite a media dos seus trabalhos: "))
    notaFinal = (mediaProvas + mediaTrabalhos) / 2

    if notaFinal > maior:
        maior = notaFinal
        maiorMatricula = matricula

    linha.append(matricula)
    linha.append(mediaProvas)
    linha.append(mediaTrabalhos)
    linha.append(notaFinal)

    matriz.append(linha)

for linha in matriz:
    print(linha)

print(f"Matricula do aluno com maior nota: {maiorMatricula}")
print(f"Maior nota final: {maior}")




