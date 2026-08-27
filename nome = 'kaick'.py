def operador():
    nome = input("Digite o nome do usuário: ").strip()
    while True:
        senha = input("Digite sua senha: ").strip()
        if senha.lower() != nome.lower():
            print("Cadastro realizado perfeitamente!")
            break
        print("Erro: a senha não pode ser igual ao seu usuário. Tente novamente.")

operador()

carrinho = []

while True:
    palavra = input('Digite o que quer comprar: ')

    if palavra == 'sair':
        break

    carrinho.append(palavra)

print('\nLista:')

for item in carrinho:
    print('', item)

compra = []
while True:
    valor = input('Digite o valor do produto: ')
    if valor.lower() == 'sair':
        break
    valor = float(valor)
    compra.append(valor)
m = max(compra)
mn = min(compra)
total = sum(compra)
media = sum(compra)/len(compra)
print(f'O valor mais alto é: R$ {m:.2f}')
print(f'O valor mais baixo é: R$ {mn:.2f}')
print(f'O valor final antes do desconto é: R$ {total:.2f}')
print(f'O desconto foi de: R$ {media:.2f}')
def fechar_conta(compra):
    if compra >100:
        desconto = compra * 0.10
    else:
        desconto= 0
    valor_final = total-desconto
    return valor_final
print(f'O valor final a ser pago é: {fechar_conta(total):.2f}')


promocoes = ["Café", "Pão Francês", "Leite", "Açúcar", "Manteiga"]
print("\n--- CONSULTA DE PROMOÇÕES ---")

consulta = input("Digite o nome de um produto para consultar se está em promoção: ")
promocoes_lowercase = [p.lower() for p in promocoes]

if consulta.lower() in promocoes_lowercase:
    print("Produto em promoção disponível!")
else:
    print("Produto sem promoção hoje.")
