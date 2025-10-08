valores = [12, 5, 23, 7, 15]

def maior_valor(lista):
    return max(lista)

def menor_valor(lista):
    return min(lista)

def ordenar_lista(lista):
    return sorted(lista)

def quantidade_elementos(lista):
    return len(lista)

def media_valores(lista):
    return sum(lista) / len(lista)

if __name__ == "__main__":
    print("Lista original:", valores)
    print("Maior valor:", maior_valor(valores))
    print("Menor valor:", menor_valor(valores))
    print("Lista ordenada:", ordenar_lista(valores))
    print("Quantidade de elementos:", quantidade_elementos(valores))
    print("Média dos valores:", media_valores(valores))
