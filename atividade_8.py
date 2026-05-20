#atividade 8
L = [5, 7, 2, 9, 4, 1, 3]
print(f"O tamanho da lista é:", len(L))
print(f"O maior valor da lista é:", max(L))
print(f"O menor valor da lista é:", min(L))
print(f"A soma dos elementos da lista é:", sum(L))
L.sort()
print("A ordem crescente é:", L)
L.sort(reverse=True)
print("A ordem decrescente é:", L)