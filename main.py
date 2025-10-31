#print("Olá, mundo!!")
#print("Primeiro passo na nossa programação Python.")

#nome = 'Luis'
#numero = 10

#print(f'{nome} camisa {numero}.')

#Usando f-string

'''
#Tarefa 1
meunome = 'Nielsen'
minhaidade = 55
#print ('Tarefa 1')
#print (f'Nome: {meunome}')
#print (f'Idade: {minhaidade}')

#Tarefa 2
numero1 = 10
numero2 = 20
soma = numero1 + numero2
#print ('Tarefa 2')
#print(f'Resultado da soma de {numero1} e {numero2} é {soma}')

#Tarefa 3
texto = 'Gang'
numero = 22
#print ('Tarefa 3')
#print (f'Imprimindo variável texto e variável número inteiro: {texto} {numero}')


# --------------------------------------------------------------------------

# Usando str.format()

#nome =  'José'
#idade = 41
#peso = 57.44444444444
#altura = 1.75

#print('Meu nome é {}, tenho {} anos e peso {} Kg.'.format(nome,idade,peso))
#print('Meu nome é {n}, tenho {i} anos e peso {p:.2f} Kg.'.format(n=nome, i=idade, p=peso))

#print(f'Meu nome é {nome}, tenho {idade} anos, peso {peso:.1f} Kg e altura de {altura}m. \nAno que vem terei a idade de {idade +1} anos.')


#----------------------------------------------------------------------------
nome = input('Digite o seu nome: ')
idade = int(input('Digite a sua idade: '))
print(f'O meu nome é {nome} e tenho {idade} anos.')
print('\n')

#----------------------------------------------------------------------------
cidade = input('Digite o nome da cidade: ')
estado = input('Digite o nome do estado: ')
print(f'A cidade de {cidade} é do estado de {estado}')
print('\n')

#----------------------------------------------------------------------------
texto1 = 'gato'
texto2 = int(4)
print('O',texto1,'tem',texto2, 'anos.')
print('\n')

#----------------------------------------------------------------------------
nota1 = 8.6
nota2 = 7.8
notamedia = (nota1 + nota2) / 2
print('A média das notas {n1} e {n2} é de {md:.1f}.'.format(n1=nota1, n2=nota2, md=notamedia))


#testar se um número é positivo
num_positivo = int(input('Digite um número inteiro: '))
if num_positivo > 0:
    print("Número digitado é positivo!")
elif num_positivo == 0:
    print("Número é nulo!")
else:
    print("Número é negativo")

#testar se um número é par ou ímpar
num_par_impar = int(input('Digite um número inteiro: '))
if num_par_impar % 2 == 0:
    print("Número digitado é par")
else:
    print("Número digitado é ímpar")

#verificar nota
nota = float(input("Digite a nota do aluno: "))

if nota >= 9:
    print("Excelente nota!")
elif nota >= 7:
    print("Boa nota!")
elif nota >= 5:
    print("Nota regular!")
else:
    print("Nota insuficiente!")

#exibir opções do menu
print("Menu: ")
print("1 - somar")
print("2 - subtrair")
print("3 - multiplicar")
print("4 - dividir")
print("\n")
opcao = int(input('Digite uma opção entre 1 e 4: '))
if opcao == 1:
    print("Você escolheu somar")
elif opcao == 2:
    print("Você escolheu subtrair")
elif opcao == 3:
    print("Você escolheu multiplicar")
elif opcao == 4:
    print("Você escolheu dividir")
else:
    print("Opção inválida!")



#programa entra pergunta a idade e se e estudante

idade = int(input("Digite a sua idade: "))
estudante = input("Você é estudante (s/n)?: ").strip().lower()
if idade < 12 or estudante == 's':
    print("Entrada Gratuita")
else:
    print ("Entrada Paga")


peso = float(input("Informe o peso: "))
altura = float(input("Informe a altura: "))
valor_imc = peso / (altura ** 2)
if valor_imc < 18.5:
    print("Abaixo do peso!")
elif 18.5 <= valor_imc < 25:
    print("Peso normal!")
elif  25 <= valor_imc < 30:
    print("Sobrepeso!")
else:
    print("Obesidade")



for => repetição com quantidade conhecida
while => repetição enquanto a condição for verdadeira

for 
para cada elemento (ou valor) em uma sequência de valores:
    execute um conjunto de valores
    

#1.contagem de 1 a 10
#  tipo: for simples
#  objetivo: imprimir os números de 1 a 10

for contador in range(1, 11):
    print(contador)

#2.tabuada de um número
#  tipo: for simples
#  objetivo: solicitar ao usuário um número e executar a tabuada de 1 a 10

numero = int(input("Digite um número: "))
for i in range (1, 11):
    tabuada = numero * i
    print(f'{numero} x {i} = {tabuada}')

#3.soma de números pares
#  tipo: for com condição
#  objetivo: calcular a soma de números pares de 1 a 100
soma_pares = int(0)
for i in range(1, 101):
    if i % 2 == 0:
        # soma_pares = soma_pares + i
        soma_pares += i
print(f"A soma dos números pares do intervalo de 1 a 100 é {soma_pares}.")


# versão alternativa usando while
num = 1
sum = 0
while num <= 100:
    if num % 2 == 0:
        sum += num
    num += 1
print(f"A soma dos números pares do intervalo de 1 a 100 é {sum}.")

# exemplo while
# menu de sistemas
while True: #loop infinito
    entrada = input("Digite 'sair' para encerrar o programa: ")
    if entrada.lower() == 'sair':
        print("Programa encerrado")
        break
'''


# Vetores
# Lista em python

# funções e métodos principais para listas
# append() - adiciona um elemento ao final da lista
# insert() - insere um elemento em uma posição específica
# remove() - remove a primeira ocorrência de um elemento
# pop() - remove e retorna o último elemento da lista (ou o elemento em uma posição específica)
# len() - retorna o tamanho da lista
# sort() - ordena os elementos da lista
# reverse() - inverte a ordem dos elementos na lista
# index() - retorna o índice da primeira ocorrência de um elemento
# count() - conta quantas vezes um elemento aparece na lista
# clear() - remove todos os elementos da lista
# copy() - cria uma cópia da lista
#split() - divide uma string em uma lista com base em um delimitador


#Lista Base
numeros = [5, 2, 9, 1, 5, 6]
# append() - adiciona um elemento ao final da lista
numeros.append(9)
print("append:", numeros)
# insert() - insere um elemento em uma posição específica
numeros.insert(2,7)
print("insert:", numeros)
# remove() - remove a primeira ocorrência de um elemento
numeros.remove(9)
print("remove:", numeros)
# pop() - remove e retorna o último elemento da lista (ou o elemento em uma posição específica)
ultimo = numeros.pop()
print("pop:", numeros, "| removido:", ultimo)
# len() - retorna o tamanho da lista
print("len:", len(numeros))
# sort() - ordena os elementos da lista
numeros.sort()
print("sort (crescente):", numeros)
numeros.sort(reverse=True)
print("sort (decrescente):", numeros)
# reverse() - inverte a ordem dos elementos na lista
numeros.reverse()
print("reverse:", numeros)
# index() - retorna o índice da primeira ocorrência de um elemento
print("index de 5:", numeros.index(5))
# count() - conta quantas vezes um elemento aparece na lista
print("count de 1:", numeros.count(1))
# copy() - cria uma cópia da lista
copia = numeros.copy()
print("copy:", copia)
# clear() - remove todos os elementos da lista
numeros.clear()
print("clear:", numeros)
#split() - divide uma string em uma lista com base em um delimitador
frase = "O rato roeu a roupa do rei de Roma"
palavras = frase.split()
print("split:", palavras)
nomes = "ana,bruno,carlos,joão"
lista_nomes = nomes.split(",")
print("split com , :", lista_nomes)
texto = "um-dois-três-quatro"
partes = texto.split("-", 2)
print("split com - e máximo 2", partes)
#join - junta os elementos de uma lista em uma única string
palavras = ['Aprender', "Pyhton", "é", "divertido"]
frase = " ".join(palavras)
print("join:", frase)

# conversão de vírgula em ponto
saldo = float(input("Digite o saldo bancário:").replace(",","."))
print(saldo)

