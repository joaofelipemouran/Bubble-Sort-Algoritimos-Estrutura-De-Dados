import array
# criação do vertor
entradas = array.array('i', [0] * 20)
tamanho = len(entradas)
# pede o imput dos numeros para armezenar no vetor
for i in range(20):
    entradas[i] = int(input(f"Digite o número para a posição {i}: "))

# pecorre pelo vetor pela esquerda é verifica se o numero da direida é maior do que o número da esquerda
for i in range(tamanho - 1):
    for j in range(tamanho - i - 1):
         # entradas[j] onde pecore pela esquerda
        # entradas[j+1] onde paecore pela direita
        if entradas[j] > entradas[j + 1]:
            # atribuição multiplica
            entradas[j], entradas[j + 1] = entradas[j + 1], entradas[j]

print(f"Array ordenado: {list(entradas)}")