#https://github.com/JohanCruz7083/Practica1-Complejidad.git
# Practica 1 - Medicion empirica de complejidad
# Analisis de Algoritmos
# Codigo base de ejemplo
# Lenguaje: Python 3

import time
import random

def recorrido_simple(lista):
    total = 0
    for x in lista:
        total += x
    return total

def doble_ciclo(lista):
    contador = 0
    for i in range(len(lista)):
        for j in range(len(lista)):
            contador += lista[i] * lista[j]
    return contador

def experimento():
    tamanios = [100, 500, 1000, 2000]
    print("Tamano | Recorrido simple (s) | Doble ciclo (s)")
    print("----------------------------------------------")

    for n in tamanios:
        datos = [random.randint(1, 100) for _ in range(n)]

        inicio = time.time()
        recorrido_simple(datos)
        t1 = time.time() - inicio

        inicio = time.time()
        doble_ciclo(datos)
        t2 = time.time() - inicio

        print(f"{n:6d} | {t1:20.6f} | {t2:15.6f}")

if __name__ == "__main__":
    experimento()