import time 
from datetime import datetime
time.sleep(0.5)
NOME = input ("INSIRA O SEU NOME :")

while not NOME.replace(" ", "").isalpha():
    print ("DIGITE APENAS LETRAS.")
    NOME = input ("INSIRA SUE NOME :")

IDADE = input("INSIRA SUA IDADE : ")

while not IDADE.replace(" ", "").isdigit():
    print ("DIGITE APENAS NUMEROS.")
    IDADE = input ("INSIRA SUA IDADE : " )

IDADE= int(IDADE)
if IDADE <= 18:
    print("Voce é Menor de idade")
elif IDADE <= 60:
    print("Voce é uma pessoa Adulto")
else:
    print("Voce ja tem uma idade avançada.")

produto = input ("Nome do produto :")
valor = input("Valor do produto ? ")
valor = valor.replace("," , ".")
valor = float(valor)
quantidade= int (input ("Quantidade ?"))

carrinho = []
carrinho.append({ 
    "produto": produto,
    "valor": valor,
    "quantidade": quantidade,
})

total = valor * quantidade

print("\n ======= RESUMO DA COMPRA =======")
print(f"Cliente : {NOME}")
print(f"Produto :{produto}")
print(f"Quantidade : {quantidade}")
print(f"Valor unitario : R${valor:.2f}")
print (f"{NOME} ,  o valor total da compra é R$ {total:.2f}\n")

time.sleep(3)

while True:
    
    time.sleep(1)
    print("\n ====Temos algumas opção no nosso menu====")
    print("1 - Adicionar mais um produto no carinho ?")
    print("2 - Ver o valor total dos produto no carrinho ?")
    print("3 - Qual sao os produto que estao no carrinho ?")
    print("4 - remover produtos do carrinho ?")
    print("5 - Sair ? ")
    
    opcao = input("Qual opção deseja ? ")
    lista_produto = ", ".join(produto)
    
    if opcao == "\n 1":
        produto = input("Nome do produto ?")
        valor = float(input("Valor do produto ?"))
        quantidade = int(input("Quantidade ? "))
        carrinho.append({"produto": produto, "valor": valor})
        print("produto adicionado")
        
        subtotal = valor * quantidade
        total += subtotal
        
        print (f"{NOME} ,  o valor total da compra é R$ {subtotal:.2f}\n") 

    elif opcao == "2":
        print (f"\n Total dos produtos adicionados no carrinho : R$ {total:.2f} ")
        
    elif opcao == "\n 3":
        produto = []
        
        for item in carrinho:
            produto.append(item["produto"])

        lista_produto = ", ".join(produto)
            
        print (f"{NOME}, Tem esses produto dentro do carrinho: {lista_produto}")

    elif opcao == "4":
        for indice, item in enumerate(carrinho):
            print(indice,"-", item["produto"])
        
        remover = int(input("\nQual produto voce deseja remover, ?" \
        " Digite o numero das opções  :"))

        carrinho.pop(remover)

        print ("Item removido")


    elif opcao == "5":
        print ("Até a proxima.")
        break

    else:
        print ("Opcao invalida! Escolha algumas da opção abaixo")




        






