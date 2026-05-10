import sqlite3
import pandas as pd

conn = sqlite3.connect('empresa_dados.db')
df = pd.read_sql_query("SELECT name, cpf,  valor_transacao FROM transacoes WHERE status ='Suspeito'", conn)

# --- ZONA DE GOVERNANÇA

def mascarar_cpf(cpf):
    # DICA: Em Python, cpf[0:3] pega os 3 primeiros caracteres
    # e cpf[-2:] pega os 2 últimos.
    cpf_protegido = cpf[0:3] + ".***.***-" +cpf[-2]
    return cpf_protegido

# Aplique a função na coluna CPF do DataFrame
# O comando .apply(funcao) faz a mágica acontecer
df['cpf'] = df['cpf'].apply(mascarar_cpf)
# --- FIM DA ZONA DE GOVERNANÇA ---
print("Relatório Auditado com Sucesso(padrão LGPD?):")
print(df.head())

conn.close()