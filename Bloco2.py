#Peça a idade e se o usuário tem carteira de motorista (s ou n)
#Mostre "Pode dirigir" se tiver 18 anos ou mais e tiver carteira
idade = int(input("Digite a idade: "))
cnh = input("Informar se tem habilitação para dirigir (s ou n)? ").strip().lower()
if idade >= 18 and cnh == 's':
    print("Pode dirigir!!!")
else:
    print("Inapto para dirigir.")


#Peça o dia da semana (ex: segunda, terça, sábado)
#Mostre "É fim de semana" se for sábado ou domingo, caso contrário mostre "Dia útil"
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
   print("Erro de digitação ou dia da semana inválido!")


#Peça a idade e se o usuário é estudante (s ou n)
#A entrada é gratuita se a pessoa tiver menos de 12 anos ou for estudante
infoidade = int(input("Digite a sua idade: "))
infoestudante = input("Informar se é estudante (s/n)?: ").strip().lower()
if infoidade < 12 or infoestudante == 's':
    print("Entrada Gratuita!!!")
else:
    print("Não preenche os requisitos para gratuidade")


#Peça um nome de usuário e uma senha
#Permita o acesso apenas se o usuário for “admin” e a senha for “1234”
#Caso contrário, mostre "Acesso negado."
nomeuser = str(input("Digite o nome do usuário: "))
nomepwd = str(input("Digite a senha: "))

if nomeuser == 'admin' and nomepwd == '1234':
    print("Login válido!!!")
else:
    print("Acesso negado")


#Pergunte se está chovendo (s ou n).
#Se não estiver chovendo, mostre "Pode sair sem guarda-chuva.", senão mostre "Leve o guarda-chuva!"
#(use o operador not)

tempochuvoso = (input("Está chovendo (s ou n): ")).strip().lower()
if not tempochuvoso == 's':
    print("Pode sair sem guarda-chuva.")
else:
    print("Leve o guarda-chuva!")

