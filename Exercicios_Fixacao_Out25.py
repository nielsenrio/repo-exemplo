# 🧩 BLOCO 1 – Operadores Lógicos (`and`, `or`, `not`)
# 🧠 Nível 1 – Aquecimento
#**Exercício 1:**
# Considere:
# x = True
# y = False
# z = True
# resultado = x and y or z
# Qual é o valor final de `resultado`?
x = bool(True)
y = bool(False)
z = bool(True)
if x and y or z:
    print("O resultado de 'x and y or z' é: True")
else:
    print("O resultado de 'x and y or z' é: False")


# 2. Imagine que um sistema de login verifica se:
# - o usuário está ativo (`ativo == True`)
# - a senha está correta (`senha_correta == True`)
# - e o usuário **não está bloqueado** (`bloqueado == False`).
# Sabendo que:
# ativo = True
# senha_correta = False
# bloqueado = False
# Qual será o resultado da expressão?
# login = ativo and senha_correta and not bloqueado
ativo = bool(True)
senha_correta = bool(False)
bloqueado = bool(False)
login = bool(None)
login = ativo and senha_correta and not bloqueado
if login:
    print("** Usuário não está bloqueado **")
else:
    print("** Usuário está bloqueado **")

# 3. Uma loja online concede desconto se o cliente for premium e o carrinho tiver valor acima de 200 reais,
#    ou se o cliente for novo e tiver cupom válido.
# premium = False
# valor_carrinho = 350
# novo_cliente = True
# cupom_valido = False
# Determine o resultado da expressão:
# desconto = (premium and valor_carrinho > 200) or (novo_cliente and cupom_valido)
premium = bool(False)
valor_carrinho = int(350)
novo_cliente = bool(True)
cupom_valido = bool(False)
desconto = bool(None)
desconto = (premium and valor_carrinho > 200) or (novo_cliente and cupom_valido)
print(f"O resultado do desconto é: {desconto}")

# 4. Um sistema só permite transação se o saldo for positivo e não estiver bloqueado, ou se o cliente for administrador.
# saldo = -10
# bloqueado = False
# administrador = True
# Avalie:
# pode_transacionar = (saldo > 0 and not bloqueado) or administrador
saldo = int(-10)
bloqueado = bool(False)
administrador = bool(True)
pode_transacionar = bool(None)
pode_transacionar = (saldo > 0 and not bloqueado) or administrador
if pode_transacionar:
    print("Transação liberada")
else:
    print("Transação não liberada")

# 5. Um sensor em um prédio dispara um alerta se:
# houver movimento e for noite,
# ou se não houver energia,
# mas não dispara se estiver em modo manutenção.
# Considere:
# movimento = True
# noite = False
# energia = True
# modo_manutencao = False
# Avalie o resultado da expressão:
# alerta = ((movimento and noite) or not energia) and not modo_manutencao
movimento = bool(True)
noite = bool(False)
energia = bool(True)
modo_manutencao = bool(False)
alerta = bool(None)
alerta = ((movimento and noite) or not energia) and not modo_manutencao
if alerta:
    print(f"O resultado é: {alerta}. ** sensor dispara o alerta **")
else:
    print(f"O resultado é: {alerta}. ** sensor não dispara o alerta **")


# ⚙️ BLOCO 2 – Incrementadores e Decrementadores (`+=`, `=`, `++`, `-`)
# 🧠 Nível 1 – Incremento simples
# 1.
# x = 3
# x += 1
# print(x)
# Qual será o resultado exibido?
x = int(3)
x += 1
print(f"O valor de 'x' é: {x}")

# 2.*
# a = 5
# b = 2
# a += b * 3
# print(a)
# Explique passo a passo o raciocínio.
'''
O valor atribuído a variável 'a' é igual 5 (cinco) e 'b', igual a 2 (dois). 
Na expressão 'a += b * 3', temos o 'b' x 3, logo, 2 x 3 é igual a 6 (seis) e este resultado da multiplicação é atribuído a variável 'a', 
adicionando 6 (seis) ao valor já declarado anteriormente de 'a'; logo, 'a' passou a ter 5 + 6, igual a 11(onze).
'''
a = int(5)
b = int(2)
a += b * 3
print(a)


# 3.
# x = 10
# y = 5
# x -= y
# y += x
# print(x, y)
# Qual é o valor final de `x` e `y`?
x = int(10)
y = int(5)
x -= y
y += x
print(f"O valor final de 'x' é {x} e de 'y' é {y}")


# 4.
# a = 4
# b = 3
# a += 2
# b -= 1
# a = a * b
# print(a, b)
# Qual o resultado e a sequência de execução?
a = int(4)
b = int(3)
a += 2
b -= 1
a = a * b
print(f"O valor final de 'a' é: {a}")


# 5.
# saldo = 100
# saques = 2
# limite = 3
# if saques < limite:
#    saldo -= 20
#    saques += 1
# print(saldo, saques)
# O que será exibido?
# E se rodarmos o mesmo trecho novamente?
saldo = int(100)
saques = int(2)
limite = int(3)
novo_saque = str('s')
while saldo > limite and novo_saque == 's':
    saldo -= 20
    saques += 1
    print(f"Saldo é de: {saldo}")
    novo_saque = str(input("Deseja fazer novo saque (s/n)? ").strip().lower())
else:
    print("Saldo insuficente para continuar a operação")


# Desafio final – Fluxo completo
# Simule um sistema bancário que verifica:
# Se o cliente pode sacar, desde que tenha saldo suficiente e não tenha atingido o limite de saques.
# Cada saque reduz o saldo em 50 e incrementa o número de saques.
# Se o cliente tentar sacar sem saldo ou após atingir o limite, uma mensagem deve ser exibida.
# saldo = 120
# saques = 2
# limite_saques = 3
#
# if saldo >= 50 and saques < limite_saques:
#    saldo -= 50
#    saques += 1
#    print("Saque realizado com sucesso!")
# else:
#    print("Operação negada.")
#
# print("Saldo atual:", saldo)
# print("Saques realizados:", saques)

# 💬 **Tarefa:**
# 1. Execute o código acima três vezes e observe o comportamento.
# 2. Identifique **em qual execução o sistema nega o saque**.
# 3. Explique o motivo utilizando operadores lógicos e incrementadores.
saldo = int(120)
saques = int(1)
limite_saques = int(3)
while saques <= limite_saques:
    if saldo >= 50:
        saldo -= 50
        saques += 1
        print("Saque realizado com sucesso!")
    else:
        print("Operação negada.")
        break


