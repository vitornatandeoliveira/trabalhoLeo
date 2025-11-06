import time
import random

# 🔍 1. BUSCA EM LISTA

def pesquisa_sequencial(lista, valor):
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i] == valor:
            return i, comparacoes
    return -1, comparacoes


def pesquisa_binaria(lista, valor):
    inicio, fim = 0, len(lista) - 1
    comparacoes = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if lista[meio] == valor:
            return meio, comparacoes
        elif lista[meio] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes


# 🔄 2. ORDENAÇÃO

def ordenacao_selecao(lista):
    lista = lista.copy()
    n = len(lista)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return lista


def quicksort(lista):
    if len(lista) <= 1:
        return lista
    else:
        pivo = lista[len(lista)//2]
        menores = [x for x in lista if x < pivo]
        iguais = [x for x in lista if x == pivo]
        maiores = [x for x in lista if x > pivo]
        return quicksort(menores) + iguais + quicksort(maiores)


# 🧮 3. RECURSIVIDADE

def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n-1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def soma_lista(lista):
    if not lista:
        return 0
    return lista[0] + soma_lista(lista[1:])


# ===========================
# TESTES
# ===========================
if __name__ == "__main__":

    print("=== BUSCA EM LISTA ===")
    lista_busca = random.sample(range(1000), 100)
    valor_procurado = lista_busca[50]

    # Pesquisa Sequencial
    inicio = time.time()
    pos, comp = pesquisa_sequencial(lista_busca, valor_procurado)
    tempo_seq = time.time() - inicio
    print(f"Sequencial -> Posição: {pos}, Comparações: {comp}, Tempo: {tempo_seq:.6f}s")

    # Pesquisa Binária
    lista_ordenada = sorted(lista_busca)
    inicio = time.time()
    pos, comp = pesquisa_binaria(lista_ordenada, valor_procurado)
    tempo_bin = time.time() - inicio
    print(f"Binária -> Posição: {pos}, Comparações: {comp}, Tempo: {tempo_bin:.6f}s")

    print("\n=== ORDENAÇÃO ===")
    lista_ord = random.sample(range(10000), 1000)

    # Seleção
    inicio = time.time()
    ordenada_sel = ordenacao_selecao(lista_ord)
    tempo_sel = time.time() - inicio
    print(f"Ordenação por Seleção: {tempo_sel:.6f}s")

    # Quicksort
    inicio = time.time()
    ordenada_quick = quicksort(lista_ord)
    tempo_quick = time.time() - inicio
    print(f"Quicksort: {tempo_quick:.6f}s")

    # sorted()
    inicio = time.time()
    ordenada_builtin = sorted(lista_ord)
    tempo_builtin = time.time() - inicio
    print(f"Função sorted(): {tempo_builtin:.6f}s")

    print("\n=== RECURSIVIDADE ===")
    print("Fatorial(5):", fatorial(5))
    print("Fibonacci(10):", fibonacci(10))
    print("Soma lista [1,2,3,4,5]:", soma_lista([1,2,3,4,5]))