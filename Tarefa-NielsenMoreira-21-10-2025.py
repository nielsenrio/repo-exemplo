#🧩 BLOCO 1 — Estruturas de decisão
#1. Número positivo
#Peça ao usuário para digitar um número inteiro
#Mostre "Número positivo" se o número for maior que zero
num_inteiro = int(input("Digite um número inteiro: "))
if num_inteiro > 0:
    print("Número positivo!")
elif num_inteiro == 0:
    print("Número é nulo")
else:
    print("Número negativo")


#2. Verificação de idade
#Peça a idade do usuário
#Se for maior ou igual a 18, mostre "Maior de idade", caso contrário, "Menor de idade"
idade_check = int(input("Digite a idade do usuário: "))
if idade_check >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")


#3. Par ou ímpar
#Peça um número inteiro
#Mostre "Par" se o número for divisível por 2, caso contrário, mostre "Ímpar"
par_impar_check = int(input("Digite um número inteiro: "))
if par_impar_check % 2 == 0:
    print("Par")
else:
    print("Ímpar")


#4. Classificação da nota
#Peça uma nota de 0 a 10
#Mostre:
#"Excelente" se nota ≥ 9
#"Bom" se nota ≥ 7
#"Regular" se nota ≥ 5
#"Insuficiente" se nota < 5
nota_check = float(input("Digite a sua nota: "))
if nota_check >= 9:
    print("Excelente")
elif nota_check >= 7:
    print("Bom")
elif nota_check >= 5:
    print("Regular")
else:
    print("Insuficiente")


#5. Maior de dois números
#Peça dois números inteiros
#Mostre qual deles é o maior
#Se forem iguais, mostre "Os números são iguais."
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
if numero1 > numero2:
    print(f'O número {numero1} é maior do que {numero2}.')
elif numero1 == numero2:
    print(f'Os números {numero1} e {numero2} são iguais!!!')
else:
    print(f'O número {numero1} é menor do que {numero2}.')


#🧩 BLOCO 2 — Operadores lógicos
#6. Pode dirigir
#Peça a idade e se o usuário tem carteira de motorista (s ou n)
#Mostre "Pode dirigir" se tiver 18 anos ou mais e tiver carteira
idade = int(input("Digite a sua idade: "))
cnh_check = input("Possui carteira de motorista (s ou n): ").strip().lower()
if idade >= 18 and cnh_check == 's':
    print("Pode dirigir")
else:
    print("Inapto para dirigir")


#7. Fim de semana
#Peça o dia da semana (ex: segunda, terça, sábado)
#Mostre "É fim de semana" se for sábado ou domingo, caso contrário mostre "Dia útil."
diadasemana = input("Informe o dia da semana: ").strip().lower()
if diadasemana == 'sábado':
    print("É fim de semana!!!")
elif diadasemana == 'domingo':
    print("É fim de semana!!!")
elif diadasemana == 'segunda':
    print("É dia útil")
elif diadasemana == 'terça':
    print("É dia útil")
elif diadasemana == 'quarta':
    print("É dia útil")
elif diadasemana == 'quinta':
    print("É dia útil")
elif diadasemana == 'sexta':
    print("É dia útil")
else:
   print("Erro de digitação!!!")


#8. Entrada gratuita
#Peça a idade e se o usuário é estudante (s ou n)
#A entrada é gratuita se a pessoa tiver menos de 12 anos ou for estudante
infoidade = int(input("Digite a idade: "))
infoestudante = input("Informar se é estudante (s ou n)?: ").strip().lower()
if infoidade < 12 or infoestudante == 's':
    print("Entrada Gratuita!!!")
else:
    print("Não preenche os requisitos para a gratuidade")


#9. Pode acessar o sistema
#Peça um nome de usuário e uma senha
#Permita o acesso apenas se o usuário for “admin” e a senha for “1234”
#Caso contrário, mostre "Acesso negado."
nomeuser = str(input("Digite o nome do usuário: "))
userpwd = str(input("Digite a senha: "))
if nomeuser == 'admin' and userpwd == '1234':
    print("Login válido!!!")
else:
    print("Acesso negado")


#10. Chuva e guarda-chuva
#Pergunte se está chovendo (s ou n)
#Se não estiver chovendo, mostre "Pode sair sem guarda-chuva.", senão mostre "Leve o guarda-chuva!"
#(use o operador not)
comchuva_check = input("Está chovendo (s ou n): ").strip().lower()
if not comchuva_check == 's':
    print("Pode sair sem guarda-chuva.")
else:
    print("Leve o guarda-chuva!")


#🧩 BLOCO 3 — Junção de tudo
#11. Loja de descontos
#Peça o valor da compra (float) e se o cliente tem cupom (s ou n).
#Se o valor for acima de 100 ou tiver cupom, aplique 10% de desconto e mostre o novo valor.
#Caso contrário, mostre o valor original.
valor_produto = float(input("Digite o valor do produto: "))
cupom_check = input("Tem cupom de desconto =CUPOM10= (s ou n): ").strip().lower()
valor_teto = int(100)
valor_desconto = float(0)
if valor_produto > valor_teto or cupom_check == 's':
    valor_desconto = valor_produto * 0.10
    valor_produto = valor_produto - valor_desconto
    print(f'O valor do produto com 10% de desconto é de {valor_produto} reais.')
else:
    print(f'O valor do produto é de {valor_produto} reais.')


#12. Cadastro de usuário
#Peça o nome (str), idade (int) e se o usuário concorda com os termos (s ou n).
#Mostre "Cadastro concluído" apenas se o usuário tiver idade ≥ 13 e tiver respondido “s”.
nome_user = str(input("Digite o nome do usuário: "))
idade_user = int(input("Digite a idade do usuário: "))
termos_check = input("Usuário concorda com os termos (s ou n): ").strip().lower()
if idade_user >= 13 and termos_check == 's':
    print("Cadastro concluído!")
else:
    print("Cadastro não efetivado.")


#13. Classificação de IMC
#Peça o peso (float) e a altura (float).
#Calcule o IMC: peso / (altura²).
#Mostre:
#Abaixo do peso se IMC < 18.5
#Peso normal se IMC entre 18.5 e 24.9
#Sobrepeso se IMC entre 25 e 29.9
#Obesidade se IMC ≥ 30
peso = float(input("Informe o peso: "))
altura = float(input("Informe a altura: "))
valor_imc = (peso / (altura ** 2))
if valor_imc < 18.5:
    print("Abaixo do peso!")
elif 18.5 <= valor_imc < 25:
    print("Peso normal!")
elif  25 <= valor_imc < 30:
    print("Sobrepeso!")
else:
    print("Obesidade")


#14. Verificação de login com tentativa
#Peça o nome de usuário e senha.
#Se usuário for “admin” e senha “1234”, mostre "Login bem-sucedido."
#Caso contrário, pergunte se o usuário quer tentar novamente (s ou n).
#Se responder “s”, mostre "Tente novamente.", senão mostre "Acesso encerrado."
useradmin_check = str(input("Digite o nome do usuário: "))
useradmin_pwd = input("Digite a senha: ")
if not useradmin_check == 'admin' or not useradmin_pwd == '1234':
    tentativa_check = input("Usuário quer tentar novamente (s ou n): ").strip().lower()
    if tentativa_check == 's':
        print("Tente novamente")
    else:
        print("Acesso encerrado")
else:
    print("Login bem-sucedido!")


#15. Sistema de aprovação de bolsa
#Peça a renda mensal (float) e a nota (float).
#O aluno tem direito à bolsa se a renda for menor que 2000 e a nota maior ou igual a 8.
#Mostre "Aprovado para bolsa" ou "Não aprovado."
valor_renda = float(input("Informe o valor da renda: "))
valor_nota = float(input("Informe a nota: "))
renda_teto = 2000
if valor_renda < renda_teto and valor_nota >= 8:
    print("Aprovado para bolsa")
else:
    print("Não aprovado")