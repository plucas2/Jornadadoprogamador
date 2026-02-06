print('1 - Dólar')
print('2 - Euro')

opcao = int(input('Escolha a moeda: '))
valor = float(input('Valor em R$: '))

if opcao == 1:
    cotacao = 5.33
    moeda = 'USD'
elif opcao == 2:
    cotacao = 5.35
    moeda = 'EUR'
else:
    print('Opção inválida.')
    exit()

resultado = valor / cotacao
print(f'R${valor:.2f} = {resultado:.2f} {moeda}')