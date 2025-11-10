import mysql.connector 
from Model.conexaoDAO import ConexaoDAO
from Model.categoriasDAO import CategoriaDAO
from Model.produtosDAO import ProdutoDAO


# Criação de objetos que serão posteriormente utilizados
conexao = ConexaoDAO()
categoria_Obj = CategoriaDAO()
produto_Obj = ProdutoDAO()

class SaidaDAO:

    ''' CRUD '''
    # Função para adicionar uma nova saída ao banco de dados    
    def add_saida_DAO(self, produtoid, categoriaid, quantidade, data):
        if conexao.banco_conectado()[0]:
            db_config = conexao.dados_db()
            try:
                conn = mysql.connector.connect(**db_config)
                cursor = conn.cursor()
                query = "INSERT INTO saidas (produto_id, categoria_idS, quantidade, data_saida) VALUES (%s, %s, %s, %s)"
                cursor.execute(query, (produtoid, categoriaid, quantidade, data))
                conn.commit()
                cursor.close()
                conn.close()
                return [True]
            except mysql.connector.Error as err:
                print(f"Erro: {err}")
                return [False, "Erro ao adicionar entrada", 500]
        else:
            return [False, "Erro na conexão com o banco de dados", 500]
       
    # Retorna todas as saídas encontradas no banco de dados e suas informações.     
    def visualizar_saidas_DAO(self):
        if conexao.banco_conectado()[0]:
            db_config = conexao.dados_db()
            try:
                conn = mysql.connector.connect(**db_config)
                cursor = conn.cursor(dictionary=True)
                query = """     SELECT
                                    s.*,
                                    c.nome AS nome_categoria,
                                    p.nome AS nome_produto
                                FROM
                                    saidas AS s
                                INNER JOIN
                                    categorias AS c ON s.categoria_idS = c.categoriaid
                                INNER JOIN
                                    produtos AS p ON s.produto_id = p.produtoid 
                    """
                cursor.execute(query)
                results = cursor.fetchall()
                cursor.close()
                conn.close()
                return results
            except mysql.connector.Error as err:
                print(f"Erro: {err}")
                return []
            