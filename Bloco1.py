
Bloco 1 – Fundamentos e Lógica Básica
Objetivo: Compreender variáveis, tipos de dados e operações simples.

Exemplos Resolvidos
• Exemplo 1: Solicitação de um número ao usuário e exibição do dobro desse número.
numero = int(input('Digite um número: ')) print('O dobro é', numero * 2)
• Exemplo 2: Recebimento do nome do usuário e saudação personalizada.
nome = input('Qual seu nome? ') print('Olá,', nome)

Exercícios Propostos
• Crie um programa que leia dois números e mostre a soma.
• Leia o nome e a idade e exiba uma mensagem personalizada.
• Converta graus Celsius em Fahrenheit.
• Calcule a média de duas notas informadas.
• Transforme minutos em horas e minutos.
• Mostre o antecessor e o sucessor de um número.
• Calcule a área de um retângulo.
• Leia o preço de um produto e mostre com 10% de desconto.
• Converta reais para dólares (valor fixo da cotação).
• Crie um programa que mostre o quadrado e o cubo de um número.




#Crie um programa que leia dois números e mostre a soma
numero1 = int(input('Digite um número inteiro: '))
numero2 = int(input('Digite um segundo número inteiro: '))
soma = numero1 + numero2
print('A soma dos números {n1} e {n2} é igual a {sm}.'.format(n1=numero1, n2=numero2, sm=soma))
print('\n')

#Leia o nome e a idade e exiba uma mensagem personalizada.
nome1 = input('Digite o nome: ')
idade1 = int(input('Digite a idade: '))
print(f'O nome digitado é {nome1} e ele tem {idade1} anos')
print('\n')

#Converta graus Celsius em Fahrenheit.
valorcelsius1 = float(input('Digite o valor da temperatura, em graus Celsius: '))
celsiustofahrenheit = (valorcelsius1 * 1.8) + 32
print(f'O valor de {valorcelsius1} em graus Celsius corresponde a {celsiustofahrenheit} graus em Fahrenheit.')
print('\n')

#Calcule a média de duas notas informadas.
nota1 = int(input('Digite a primeira nota: '))
nota2 = int(input('Digite a segunda nota: '))
media1 = (nota1 + nota2) / 2
print(f'A média das notas é igual a {media1}')
print('\n')

#Transforme minutos em horas e minutos.
valorminuto = int(input('Digite os minutos desejados: '))
mintohora = valorminuto // 60
minrestante = valorminuto % 60
print(f'{valorminuto} minuto(s) corresponde(m) a {mintohora} hora(s) e {minrestante} minuto(s)')
print('\n')

#Mostre o antecessor e o sucessor de um número
numerodigit = int(input('Digite um número: '))
sucessor = numerodigit + 1
antecessor = numerodigit - 1
print(f'O número sucessor de {numerodigit} é {sucessor} e o seu antecessor é {antecessor}')
print('\n')

#Calcule a área de um retângulo.
valorbase = int(input('Digite o valor da base do retângulo: '))
valoraltura = int(input('Digite o valor da altura do retângulo: '))
valorarea = valorbase * valoraltura
print(f'O retângulo cuja base = {valorbase} e altura = {valoraltura}, tem área igual a {valorarea}.')
print('\n')

#Leia o preço de um produto e mostre com 10% de desconto.
precoprod = float(input('Digite o preço do produto: '))
reajprod = precoprod * 1.10
print(f'O valor do produto é de R$ {precoprod:.2f}, se acrescido de 10%, passa a custar R$ {reajprod:.2f}')
print('\n')

#Converta reais para dólares (valor fixo da cotação).
cotacaodolar = 5.53
valorreal = float(input('Digite o valor em reais: '))
realtodolar = valorreal / cotacaodolar
print(f'Cotação do dólar: R$ {cotacaodolar:.2f}.\nPara R$ {valorreal:.2f} o valor convertido em dólar é de U$ {realtodolar:.2f}')
print('\n')

#Crie um programa que mostre o quadrado e o cubo de um número.
numerotoconverte = float(input('Digite um número: '))
numtoquadrado = numerotoconverte ** 2
numtocubo = numerotoconverte ** 3
print(f'O numero {numerotoconverte:.2f} elevado ao quadrado corresponde a {numtoquadrado:.2f} e elevado ao cubo é igual a {numtocubo:.2f}')


