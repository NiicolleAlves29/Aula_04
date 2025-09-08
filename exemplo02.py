#MATCH CASE
print(
'''
1- Hamburguer
2- Pizza
3- Salada
'''
)

opcao = input('Escolha um lanche:')
match opcao:
    case '1':
        print('Hamburgue')
    case '2':
        print('Pizza')
    case '3':
        print('Salada')   
    case _:
        print('Opcção Inválida!')     


# Exemplo 2
nota = float(input('Informe a nota do aluno:'))
match nota:
    case 1 | 2 | 3:  #n if 1 <= n <= 3:
        print('Desepenho Muito Baixo')
    case 4 | 5 | 6:  #n if 4 <= n <= 6:
        print('Razoável, mas precisa melhorar')   
    case 7:
        print('Bom')
    case n if 8 <= n <= 10:
        print('Excelente')
    case _:
        print('Nota Inválida!')    
         
  




