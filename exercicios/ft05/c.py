from random import random
from statistics import mean

lista = []
for _ in range(100):
    lista.append(random())

print('Maior número:', max(lista))
print('Menor número:', min(lista))
print('Soma dos números:', sum(lista))
print('Média dos números gerados:', mean(lista))
