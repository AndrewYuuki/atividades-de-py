#exercício 01:
#uma empresa decidiu dar um bonus de 15% sobre o faturamento total para a equipe de vendas. Crie um programa para calcular o valor do bônus e o faturamento final da empresa após substituir esse bônus.
#3 Faruramento inicial:50.000
#percentual de bônus: 0.15
#Ao mostrar o resultado, mostre apenas duas casas decimais
inicial = 50000
dif = input("""seu faturamento inicial foi diferente de 50000? """)
bonus = inicial * 0.15
total = bonus + inicial
if dif == "sim":
    brisa = float(input("qual o valor"))
    bonus2 = brisa * 0.15
    total2 = brisa + bonus2
    print(f"seu salario final foi de {total2: .2f} mais o bonus de 15% que foi de {bonus2: .2f}")
else:
    print (f"seu faturamento foi de {total} contando com o bonus que foi de {bonus: .2f}")