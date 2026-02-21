"""
  Cap04 - Atividade 01
  Tabuada

  Objetivos:
  Nesta atividade você vai montar uma Tabuada usando a estrutura de Loop do For e range.

  Comandos utilizados:
  Comandos for e range
"""


from os import system, name
system('cls') if(name=='nt') else system('clear')

print('*****Tabuada Simples*****')
m = int(input('Informe o Multiplicador: '))
for i in range(1,11):
    print(f'{i}x{m}={m*i}')
print('---------------------')