# Solicite ao usuário que escolha um método de pagamento: "pix", "cartão" ou "dinheiro". 
# Mostre uma mensagem diferente para cada opção, como “Pagamento instantâneo via Pix” ou 
# “Pagamento processado no cartão.”

import os
metodo = str(input("Digite o método desejado (pix, cartão, dinheiro): "))

if metodo == "pix":
    print("Pagamento instantâneo via Pix.")

elif metodo == "cartão":
    print("Pagamento processado no cartão. ")

elif metodo == "dinheiro":
    print("Pagamento em contagem, aguarde.")
else: 
    print("Opção não identificada.")