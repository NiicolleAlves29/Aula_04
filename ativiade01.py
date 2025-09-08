valorcompra= float(input('Digite o valor da compra:'))

if valorcompra > 250 :
 desconto = valorcompra * 0.16
 valorfinal = valorcompra - desconto

 print(f'Valor da compra com desconto: r${valorfinal:.2f}')     

else :
 print(f'Valor da compra sem desconto: r$ {valorcompra:.2f}')           

