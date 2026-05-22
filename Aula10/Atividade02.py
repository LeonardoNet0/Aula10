# def processar_venda():
#     limite = 100.0
# multa_kg = 4.0

# while True:
# try:
# peso = float(input("Digite a quantidade de KG: "))
            
# if peso <= limite:
# print("Dentro do limite permitido. Venda realizada com sucesso!")
# break 
                
# excesso = peso - limite
#  multa = excesso * multa_kg
#             print(f"Limite excedido em {excesso:.2f} kg.")
#             print(f"Valor da multa: R$ {multa:.2f}")
#             print("Por favor, insira uma carga válida dentro do limite.")

#         except ValueError:
#             print("Erro: Digite apenas números válidos usando pontos para decimais (ex: 102.5).")
            
#         finally:
          
# print("-" * 40) 





def processar_venda(peso):
   limite = 100
   multa = 4 
     
     
    if peso < limite:
        print('dentro do limite.')
        
    else:
        excesso = peso - limite
        multa = excesso * 4
        print(f"Multa de R$ {multa}")
    
try:
    peso = float(input("Digite o peso: "))
    processar_venda(peso)
    except ValueError:
    print("Erro: Você não digitou um número.")

 finally:
    print("Operação finalizada.")
