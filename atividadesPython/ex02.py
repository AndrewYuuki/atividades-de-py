#exercício 02 
#uma empresa começou o dia com 320 unidades de mouses gamers no estoque. durante o dia, foram vendidos 83 unidades e chegaram mais 112 de um fornecedor. Crie um programa que mostre o estoque inicial, a quantidade vendida, a reposição e o estoque final do dia
inicialB = 320
ganhosB = 112
perdasB = 83
totalB = inicialB + ganhosB + perdasB
print(f"o modelo base você ficaria com {totalB}")
dif = input("seu estoque foi diferente? 'sim' - 'não'")
if dif == "sim" "s" "si":
    inicialM = int(input("qual foi o seu inicial?"))
    ganhosM = int(input("quais foram seus ganhos?"))
    perdasM = int(input("quais foram suas perdas"))
    totalM = inicialM + ganhosM - perdasM
    print(f"seu total final foi de {totalM}")
else:
    print(f"seu total foi de {totalB}")