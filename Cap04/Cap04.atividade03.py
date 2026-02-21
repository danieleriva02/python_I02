"""
  Cap04 - Atividade 03
  Verificar Número Primo

  Objetivos:
  Nesta atividade você vai verificar se um número é primo ou não e ainda indicar quem é o menor divisor deste número, usando o While para o realizar o loop.

  Comandos utilizados:
  Comando f com variável de substituição, comando while e break e if ternário
"""
from os import system, name
system('cls') if(name == 'nt') else system('clear')

numero = int(input("Digite um número inteiro: "))
i = 2
divisor = 0
tipo = 'O número deve ser maior que 2'
# usaremos o while para criar o loop
while(i<numero):
     tipo = 'o número é primo'
     x = numero %  i
     # Se o resto = 0 não é primo
     if (x==0):
          tipo = "o numero não é primo"
          divisor = i
          break #encerra o loop
     i+=1
print(tipo)
print(f'o menor divisor é: {divisor}' if divisor > 0 else ' ')
