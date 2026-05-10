import pandas as pd
from governanca_mascaramento import df #Vamos importar o resultado do seu código anterior

def verificar_governanca(dataframe):
    # LÓGICA: Se houver algum CPF que NÃO tenha '*' nele...
    # O comando .str.contains('*') retorna True ou False
    problemas = dataframe[~dataframe['cpf'].str.contains('\*', na=False)] # .str.contains('\*') Procura o caractere * em cada linha da coluna CPF. Usamos \* porque o asterisco é um caractere especial em expressões regulares, então a barra
    # ~ (Operador Tilde ~): No Pandas, isso significa NOT (negação). Ou seja, ele seleciona as linhas onde o CPF NÃO contém o asterisco.
    if not problemas.empty:
        print("❌ FALHA NO CI/CD: Foram encontrados dados não protegidos!")
        print(problemas)
        return False
    else:
        print("✅ TESTE DE QUALIDADE PASSOU: Todos os dados estão anonimizados.")
        return True
# Executa o teste
sucesso = verificar_governanca(df)

if sucesso:
    # Só salvamos o arquivo final se o teste de governança passar!
    df.to_csv('relatorio_final_seguro.csv', index=False, sep=';', encoding='utf-8-sig') #  sep=';': Força o Python a usar o separador que o Excel brasileiro adora.encoding='utf-8-sig': Garante que acentos e caracteres especiais apareçam
    print("🚀 Relatório exportado com sucesso!")