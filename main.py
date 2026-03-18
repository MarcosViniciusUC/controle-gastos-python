gastos = []
while True:
 print('\n1- adicionar gastos')
 print('2- listar gastos')
 print('3- ver total gasto')
 print('4- sair')

 escolha = input('Digite o número que corresponde à ação desejada ')

 if escolha == '1':
     nome = input('Digite aqui o nome referente ao gasto: ')
     valor = float(input('Digite aqui o valor do gasto: '))
     gastos.append((nome, valor))

 elif escolha == '2':
     print('Lista de gastos: ')
     for i, gasto in enumerate(gastos):
        print(i +1, gasto[0],'R$', gasto[1])
 elif escolha == '3' :
     total = 0
     for gasto in gastos:
        total += gasto[1]
     print('Esse é o seu total de gastos R$', f"{total:.2f}")
 elif escolha == '4':
    break
 else:
    print('opção inválida')