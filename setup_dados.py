import pandas as pd  #pandas (como pd): É a biblioteca principal para manipulação de dados. Ela cria o DataFrame, que funciona como uma planilha de Excel dentro do Python.
import sqlite3
import random


# Criando dados fictícios para o projeto
data = {
    'id_cliente': range(1,101), #id_cliente: Usa range(1, 101) para criar números sequenciais de 1 a 100.
    'name': [f'Cliente{i}' for i in range(1, 101)],
    'cpf': [f'{random.randint(100,999)}. {random.randint(100,999)}.{random.randint(100,999)}-{random.randint(10,99)}' for _ in range(100)], # Gera números aleatórios e os formata com pontos e traços para simular um CPF real.
    'email': [f'cliente{i}@exemplo.com' for i in range(1,101)],
    'valor_transacao': [round(random.uniform(10.0, 10000.0), 2) for _ in range(100)], # ara gerar valores decimais (float) entre 10 e 10 mil reais, arredondados para 2 casas decimais.
    'status': [random.choice(['Concluido', 'pendente', 'Suspeito']) for _ in range(100)] # Escolhe aleatoriamente uma das três opções: 'Concluido', 'Pendente' ou 'Suspeito'.
    
}

df = pd.DataFrame(data)

#Salvando em um banco de dados local (SQLite) para usarmos SQL depois
conn = sqlite3.connect('empresa_dados.db') # Cria uma conexão com um arquivo chamado empresa_dados.db. Se o arquivo não existir, ele é criado na hora.
df.to_sql('transacoes', conn, index=False, if_exists='replace') # Este comando faz o trabalho pesado:
conn.close() # Fecha a conexão para liberar memória e evitar corrupção de arquivos.

print("✅ Banco de dados 'empresa_dados.db' criado com 100 transações!")