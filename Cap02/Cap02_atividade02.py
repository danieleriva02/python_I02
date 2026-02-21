"""Receber a entrada de dois valores correspondentes aos lados de um retangulo em centimetros e  realizar o 
cálculo da área de um retangulo
+ soma
- subtração
* multiplicação
/ Divisão"""

import os
os.system ('cls')
lado_A = int(input('informe o tamanho do lado A do retangulo:'))
lado_B = int(input(('informe o tamanho do lado B do retangulo:')))
Area = lado_A*lado_B
print(Area)