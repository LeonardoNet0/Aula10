   total_produzido = float(input('informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / total_produzido
    print(f'Media produzida: {media_por_vendedores}')

#exceçoes multiplas
except Exception as e:
    print(f'\nErro Inesperado! {e}')