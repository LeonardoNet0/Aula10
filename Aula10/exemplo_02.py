
print('\nMedia por funcionários')
print(30*'-')

try:

     #bloco de instruções
    total_produzido = float(input('informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / total_produzido
    print(f'Media produzida: {media_por_vendedores}')

#exceçoes multiplas
except Exception as e:
    print(f'\nErro Inesperado! {e}')



else:   
    print('\nDentro do Else:')
    print(f'Media produzida: {media_por_vendedores}')

finally:
    print('Programa finalizado! ') 
   #--------------------------------------------------------------


#    def realizar_saque(saldo_atual: float) -> float:
#     """Processa a entrada do usuário e realiza o saque se válido."""
#     try:
#         valor_saque = float(input('Valor que deseja sacar: R$ '))
        
#         if valor_saque <= 0:
#             print('\n[Erro] O valor do saque deve ser maior que zero.')
#             return saldo_atual
            
#         if valor_saque > saldo_atual:
#             print(f'\n[Erro] Saldo insuficiente. Seu saldo atual é R$ {saldo_atual:.2f}')
#             return saldo_atual
            
#         # Se passou pelas validações, atualiza o saldo
#         novo_saldo = saldo_atual - valor_saque
#         print(f'\n✓ Saque realizado com sucesso!')
#         print(f'Novo saldo: R$ {novo_saldo:.2f}')
#         return novo_saldo

#     except ValueError:
#         print('\n[Erro] Entrada inválida. Por favor, digite apenas números.')
#         return saldo_atual

# # Execução do programa
# if __name__ == '__main__':
#     saldo = 1000.00
#     saldo = realizar_saque(saldo)