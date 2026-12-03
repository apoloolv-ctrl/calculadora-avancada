import math


def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b


def potencia(a, b):
    return a ** b


def porcentagem(valor, percentual):
    return valor * percentual / 100


def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não existe raiz real de número negativo")
    return math.sqrt(numero)


def media(numeros):
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    return sum(numeros) / len(numeros)