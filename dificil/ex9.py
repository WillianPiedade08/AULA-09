def maior_lista(lista):
    if not lista:
        return None
    maior = lista[0]
    for num in lista:
        if num > maior:
            maior = num
    return maior
resultado = maior_lista([3, 5, 2, 8, 1])
print("O maior número da lista é:", resultado)