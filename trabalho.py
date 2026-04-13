# 1) Positivo ou Negativo
n1 = float(input("Digite um número: "))
if n1 >= 0: print("Positivo")
else: print("Negativo")

# 2) Par ou Ímpar
n2 = int(input("Digite um número: "))
if n2 % 2 == 0: print("Par")
else: print("Ímpar")

# 3) Maioridade
idade = int(input("Idade: "))
print("Maior de idade" if idade >= 18 else "Menor de idade")

# 4) Maior entre dois valores
a, b = 10, 20
if a > b: print(f"{a} é maior")
else: print(f"{b} é maior")

# 5) Aprovação
nota = 7.5
print("Aprovado" if nota >= 7 else "Reprovado")

# 6) Temperatura
temp = 32
print("Muito quente" if temp > 30 else "Clima agradável")

# 7) Múltiplo de 5
n7 = 15
if n7 % 5 == 0: print("Múltiplo de 5")

# 8) Bônus Salarial
salario = 2500
bonus = salario * 0.10 if salario > 2000 else 0
print(f"Bônus: {bonus}")

# 9) Entre 10 e 20
n9 = 15
if 10 <= n9 <= 20: print("Está entre 10 e 20")

# 10) Domingo ou Segunda
opcao = int(input("1 ou 2: "))
if opcao == 1: print("Domingo")
elif opcao == 2: print("Segunda")
else: print("Inválido")

# 11) Triângulo
l1, l2, l3 = 3, 4, 5
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print("Formam um triângulo")

# 12) Positivo, Negativo ou Zero
n12 = 0
if n12 > 0: print("Positivo")
elif n12 < 0: print("Negativo")
else: print("Zero")
