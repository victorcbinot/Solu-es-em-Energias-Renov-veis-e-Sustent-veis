import numpy as np
import time
inicio = time.time()
soma = 0
for i in range (10**6) :
    soma += i
fim = time.time()
print(fim - inicio, "segundos")

inicio = time.time()
soma_np = np.sum(np.arange(10**6))
fim = time.time()
print(fim - inicio, "segundos")
print(soma)

n = 10**6
inicio = time.time()
soma = n * (n - 1) / 2
fim = time.time()
print(fim - inicio, "segundos")
