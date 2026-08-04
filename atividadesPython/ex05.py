#A empresa wilson Log tem uma rota de entrega. Essa rota inclui as seguntes cidades
#Sao paulo, maringá, Curitiba, joinville e caxias 
# uma empresa parceira adicionou duas novas cidades: londrina e Camburiú.
#faça um codigo pra: unir as novas cidades ma lista principal;
#identificar a posição da cidade de Curitiba
#inserir pelotas ma posiçao 4 e a cidade de Florianopolis no fim da lista
#Remover a cidade que se encontra na posição 3
#Exibir uma mensagem final:"maringá é a xª cidade da rota"
cidades = ['São Paulo', 'Maringá', 'Curitiba','Joinvile', 'Caxias']

cidades.extend(['Londrina', 'Camburiú'])
print(cidades)

posicao_Curitiba = cidades.index('Curitiba')
print(posicao_Curitiba)

cidades.insert(4, 'Pelotas')
print(cidades)

cidades.append('Florianopolis')
print(cidades)

cidades.pop(3)#Joinvile
print(cidades)

posicao_MGA = cidades.index('Maringá')
print(f'Maringá é a {posicao_MGA}ª cidade da rota')