import numpy as np
import time
inicio = time.time()
soma = 0
for i in range (10**6) :
    soma += i
fim = time.time()
print(fim - inicio, "segundos")

inicio = time.time()
soma_np = np.sum(np.arrange(10**6))
fim = time.time()
print(fim - inicio, "segundos")
print(soma)

