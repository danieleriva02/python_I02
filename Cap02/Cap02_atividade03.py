import os
os.system ('cls')
NomeCompleto = input('Informe seu nome completo:')

print('Seu nome tem',len(NomeCompleto),'caracteres') #Quantidade de caracteres com espaços


print('Seu nome tem',len(NomeCompleto.replace(" ", "")),'caracteres sem espaços') #Quantidade de caracteres sem espaços


print('Seu nome emm maiusculo:',NomeCompleto.upper()) # Carater em maíusculo


print('Seu nome emm minusculo:',NomeCompleto.lower()) # Carater em minusculo


print('Primeira letra maiuscula:',NomeCompleto.capitalize()) # Primeira letra em maíuscolo


espaço = NomeCompleto.find(' ') # Encontrar o primeiro espaço


print('Se primeiro nome:', NomeCompleto[0:espaço]) #mostrar  ate o primeiro espaço
print('4 lestras do seu primeiro nome:', NomeCompleto[0:4]) #mostrar  4 letras


espaço2 = NomeCompleto.find(' ',espaço+1) #encontrar segundo espaço
print('Seu primeiro e segundo nome:', NomeCompleto[0:espaço2]) #retornar ate o segundo nome

sobrenome = NomeCompleto[espaço+1:len(NomeCompleto)] 
print('Seu sobrenome',sobrenome)

Somenteletras = NomeCompleto.replace(' ','')
print('Tem somente letras?:',Somenteletras.isalpha())

print('alfanumerico?:',Somenteletras.isalnum()) # Tem letras e números

#split pode ser usado como delimitador no qual vc quer dividir a celula em colunas 
print('Quebrar os textos  a cada espaço em branco:',NomeCompleto.split(" ")) 

print('Centralizar o nome entre *',NomeCompleto.center(80,"*"))