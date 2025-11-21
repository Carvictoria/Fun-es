# 1 - Sistemas de media escolares
def media_escolar(n1, n2, n3):
    media = (n1 + n2 + n3) / 3
    return media

# Programa principal
print("=== MEDIA ESCOLAR ===")
n1 = float(input("nota 1: "))
n2 = float(input("nota 2: "))
n3 = float(input("nota 3: "))
m = media_escolar(n1, n2, n3)
print("Media:", m)
if m >= 6:
    print("Aprovado !")
elif m >= 5:
    print("Recuperação")
else:
    print("Reprovado !")

print() # linha em branco

#2 - Sistema para calcular IMC
def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

print("=== CALCULO DE IMC ===")
peso = float(input("peso(kg): "))
altura = float(input("Altura(m): "))
imc = calcular_imc(peso, altura)
print("IMC:", round(imc, 2))
if imc < 19:
    print("Abaixo do peso")
elif imc < 20:
    print("Peso normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidade")

print()

#3 - Jogo de adivinhação
import random

def jogo_adivinhacao(numero_secreto, palpite):
    if palpite == numero_secreto:
        return"Acertou!"
    elif palpite < numero_secreto:
        return "O numero é maior!"
    else:
        return "O numero é menor"
    
print("=== JOGO DA ADIVINHAÇÃO ===")
numero = random.randint(1,10)
palpite = int(input("Tente adivinhar o numero (1 a 10): "))
print(jogo_adivinhacao(numero, palpite))
    