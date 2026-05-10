import sqlite3
import pandas as pd

conn = sqlite3.connect('empresa_dados.db')

# ESCREVA SUA QUERY SQL DENTRO DAS ASPAS
# Lembre-se: SELECT colunas FROM tabela WHERE condicao
query = """
    SELECT name,cpf, valor_transacao as Transacoes_suspeitas
    FROM transacoes
    WHERE status = 'Suspeito'
"""

df_resultado = pd.read_sql_query(query, conn)
print(df_resultado)

conn.close
