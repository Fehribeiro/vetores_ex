import random

contador = [0] * 6

for i in range(100):
    dado = random.randint(1, 6)
    contador[dado - 1] += 1

for i in range(6):
    print(f"Face {i+1}: {contador[i]} vezes")