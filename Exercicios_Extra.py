# 🌱 Parte 1 — Compreendendo a Lógica
# 1. Verdadeiro ou Falso?
#Crie um programa que mostre na tela o resultado das seguintes expressões:
#
#print(True and True)
#print(True and False)
#print(False or True)
#print(not True)
print("True and True  = True")
print("True and False = False")
print("False or True  = True")
print("not True = False")


#➡️ **Desafio:** Explique com suas palavras o que significa “and”, “or” e “not”.
# São operadores logicos, 'and' significa que duas premissas ou situações devem acontecer para satisfazer determina condição ou ação.
# Já o operador lógico 'or' significa que basta apenas uma das premissas ou situações acontecer para satisfazer determinada condição ou ação.
# Por fim, o operador lógico 'not' significa que uma determinada premissa ou situação não deve ocorrer para satisfazer a condição ou ação.


# 2. Lógica do semáforo
# Peça ao usuário duas informações:
# - O sinal está **verde**?
# - Há algum pedestre atravessando?
# Use `and` e `or` para imprimir se o carro **pode seguir** ou **deve parar**.
sinal_check = input("O sinal está **verde** (s ou n) ? ").strip().lower()
pedestre_check = input("Há algum pedestre atravessando (s ou n) ? ").strip().lower()
if sinal_check == 's' and pedestre_check == 'n':
    print("Carro **pode prosseguir**")
else:
    print("Carro **deve parar**")


# 3. Decisão de assistir filme
# Peça:
# - Está chovendo? (s/n)
# - Você tem pipoca? (s/n)
# Use:
# - `and` → assistir filme **se estiver chovendo e tiver pipoca**.
# - `or` → assistir filme **se chover ou estiver cansado**.
chuva_check = input("Está chovendo (s ou n)?: ").strip().lower()
pipoca_check = input("Você tem pipoca (s ou n)?: ").strip().lower()
cansado = bool(False)
validade = int(0)
if chuva_check == 's' and pipoca_check == 's':
    validade = 1
if chuva_check == 's' or cansado == True:
    validade = 1
elif chuva_check == 'n' and pipoca_check == 'n':
    validade = 2
elif chuva_check == 'n' or cansado == False:
    validade = 2
if validade < 2:
    print("** Assistir filme **")
else:
    print("** Não assistir filme **")


# 🌿 Parte 2 — Usando `and`, `or`, `not` com condições reais
# 4. Idade e ingresso
# O cinema oferece meia-entrada para **menores de 18 anos** ou **maiores de 60**.
# Peça a idade e use `or` para verificar se a pessoa paga meia.
idade_meia_entrada = int(input("Para verificar a meia-entrada, digite a sua idade: "))
if not idade_meia_entrada >= 18 or idade_meia_entrada > 60:
    print("** Meia entrada liberada **")
else:
    print("** Não tem direito a meia entrada **")



# 5. Login simples
# Crie um programa que pergunte:
# - Usuário
# - Senha
# Permita o acesso apenas se **usuário == "admin"** e **senha == "1234"**.
user_name = str(input("Entre com o nome do usuário: "))
user_pwd = str(input("Entre com a senha do usuário: "))
if user_name == 'admin' and user_pwd == '1234':
    print("** Acesso permitido **")
else:
    print("** Acesso Negado **")


# 6. Entrada em festa
# Peça a idade e se a pessoa tem convite.
# Use `and` e `not` para:
# - Permitir entrada se tiver **18 anos ou mais** e **convite válido**.
# - Negar entrada caso contrário.
idade_check = int(input("Qual a sua idade? "))
convite_check = str(input("Tem convite (s ou n)? ")).strip().lower()
if not idade_check >= 18 and not convite_check == 's':
    print("** Entrada não liberada **")
elif idade_check < 18 or convite_check == 'n':
    print("** Entrada não liberada **")
else:
    print("** Entrada liberada! Boa diversão! **")


## 🌼 Parte 3 — Explorando o “not” e combinações
# 7. Porta trancada
# Peça:
# - Porta está trancada? (s/n)
# - Você tem a chave? (s/n)
# Se **not trancada or tem chave**, imprima “Pode entrar”, caso contrário “Trancado!”.
tranca_check = str(input("Porta está trancada (s/n)? ")).strip().lower()
chave_check = str(input("Tem a chave (s/n)? ")).strip().lower()
if not tranca_check == 's' or chave_check == 's':
    print("Pode entrar")
else:
    print("Trancado!")


# 8. Verificação de temperatura
# Pergunte:
# - Temperatura atual
# - Está com casaco? (s/n)
# Se **temperatura < 18 and not casaco**, mostre “Vai sentir frio!”.
temperatura = float(input("Qual a temperatua atual? "))
casaco_check = str(input("Está com casaco (s/n)? ")).strip().lower()
if temperatura < 18 and not casaco_check == 's':
    print("Vai sentir frio!")
else:
    print("Não vai sentir frio.")

## 🌻 Parte 4 — Introduzindo `xor` (ou exclusivo)
# O xor (exclusive or) retorna True apenas se uma das condições for verdadeira, mas não ambas.

# 9. Lâmpada e interruptor
# Imagine uma lâmpada que liga **se apenas um** dos interruptores estiver ligado.
# Crie variáveis `interruptor1` e `interruptor2`.
# Use:
# ligada = interruptor1 != interruptor2
# Imprima se a lâmpada está **ligada** ou **desligada**.




# 10. Login com dois fatores
# Um login é aceito se **senha correta xor código SMS correto** for verdadeiro.
# Simule isso com valores booleanos.



## 🌺 Parte 5 — NOR, NAND e combinações mais complexas

> Python não tem operadores nor ou nand nativos, mas é possível simulá-los com not.
>

### 11. NOR (nem... nem)

Uma pessoa **só sai de casa** se **não estiver chovendo** nem **estiver frio**.

```python
sai_de_casa = not(chovendo or frio)
```

Teste com diferentes valores de `chovendo` e `frio`.

---

### 12. NAND (não e)

Um alarme toca **se não** ocorrer **as duas condições ao mesmo tempo**:

- Porta aberta
- Janela aberta

```python
alarme = not(porta_aberta and janela_aberta)
```

Teste todas as combinações.

---

## 🌸 Parte 6 — Desafios do dia a dia

### 13. Academia

Peça:

- Está aberto?
- É feriado?
- Você quer treinar?

Se **não for feriado e estiver aberto e quiser treinar**, mostre “Partiu academia!”

---

### 14. Verificação de empréstimo

Peça:

- Salário mensal
- Possui dívidas? (s/n)
- Valor do empréstimo desejado

A aprovação ocorre **se o salário > 2000** e **não possuir dívidas**.

---

### 15. Decisão de passeio

Peça:

- Está ensolarado?
- Está com tempo livre?
- Tem dinheiro?

Mostre se **vai passear**, **ficar em casa** ou **apenas descansar** com base nas combinações.

---

## 🌹 Parte 7 — Mini-desafio integrador

### 16. Sistema de triagem de hospital

Peça:

- A pessoa tem febre?
- Tem dor de cabeça?
- Teve contato com doente?

Use operadores lógicos para classificar o risco:

- Alto risco (todas verdadeiras)
- Médio risco (duas verdadeiras)
- Baixo risco (uma ou nenhuma)

---

## 🏠 Atividade para casa

Monte **3 situações do seu dia a dia** onde o uso de “and”, “or” ou “not” faz sentido, e transforme em código Python.

Exemplo:

> “Só tomo café se tiver pó e água quente.”

tem_po = True
agua_quente = False

if tem_po and agua_quente:
    print("Preparar café")
else:
    print("Sem café hoje :(")

"""