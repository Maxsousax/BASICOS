nome = input("digite aqui seu nome: ")
anoNas = int(input("digite aqui sua o ano que você nasceu: "))
idade = 2025 - anoNas

if idade >= 18:
    print("acesso liberado!") 
else:
    print("acesso negado!")
