#desenvolva um programa que simule um caixa eletronico 
# o sistema deve iniciar com um saldo de R$ 1000,00 e solicitar ao usuario o valor que deseja sacar.

# Apos a tentativa de saque , exiba a mensagens adequadas informando o resultado da operaçao  finalize o programa.
# Utilize a estrutura de tratamento d
 
try:
    saldo = 1000.00
    valor_saque = float(input('Valor que deseja sacar: '))
    
    if valor_saque > saldo:
        print(f'\nErro - Valor excedeu o seu saldo em conta que é R${saldo:.2f}')
    elif valor_saque <= 0:
        print('\nErro - Valor do saque deve ser positivo.')
    else:
        saldo -= valor_saque
        print(f'\nSaque realizado com sucesso! Novo saldo: R${saldo:.2f}')

except ValueError:
    print('\nErro - Digite um valor numérico válido.')




#-----------------------------------------------------------------------------------------





    





    
    

 
 
 
 
 