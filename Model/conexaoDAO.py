import mysql.connector

class ConexaoDAO:
    
    # Dados para conectar ao banco de dados
    def dados_db(self):
        return {'user': 'main',
                'password': "Abc12345",
                'host': "3.148.165.148",
                'database': "estoque"}

    # Função para se conectar ao banco de dados
    def banco_conectado(self):
        db_config = self.dados_db()
        try: 
            conn = mysql.connector.connect(**db_config)
            return [True, conn]
        except mysql.connector.Error as err:
            print(f"Falha na conexão: {err}")
            return [False, None]
