#uma loja de eletronicos tem os seguintes produtos em estoque
# monitor, teclado, mouse headset
# O gerente re pedio para adicionar webcam no final da lista
#atualizar o teclado para teclado mecanico
# verificar se temimpressora na lista
# remover o mouse da lista

estoque = ["monitor", "teclado", "mouse", "headset"]
estoque.append("webcan")
print(estoque)
posicao_teclado = estoque.index("teclado")
print(posicao_teclado)
estoque[1] = "teclado mecânico"
print(estoque)
impressora_no_estoque = "impressora" in estoque
print ("impressora no estoque?", impressora_no_estoque)
estoque.remove("mouse")
print(estoque)
estoque.insert(2, "mouse")
print(estoque)