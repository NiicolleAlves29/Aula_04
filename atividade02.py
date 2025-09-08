valor = float(input('Digite o valor da compra :'))

formadepagamento = input('Digite a forma de pagamento (avista ou parcelado)').lower()
if valor > 250 and formadepagamento == 'avista':
    desconto = valor * 0.16
    valorfinal = valor - desconto
    print(f'\nVocê ganhou 16% de desconto!')
    print(f'Valor do desconto: {desconto:.2f}')
    print(f'Valor final a pagar: {valorfinal:.2f}')

else:
    print(f'\nNão há desconto.')
    print(f'Valor a pagar: {valor:.2f}')