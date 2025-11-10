import mysql.connector 
from Model.conexaoDAO import ConexaoDAO
from Model.categoriasDAO import CategoriaDAO
from Model.produtosDAO import ProdutoDAO


# Criação de objetos que serão posteriormente utilizados
conexao = ConexaoDAO()
categoria_Obj = CategoriaDAO()
produto_Obj = ProdutoDAO()

class EntradaDAO:

    def contar_total_produtos_DAO(self):
            """Conta o número total de produtos cadastrados."""
            if conexao.banco_conectado()[0]:
                db_config = conexao.dados_db()
                try:
                    conn = mysql.connector.connect(**db_config)
                    cursor = conn.cursor()
                    query = "SELECT COUNT(*) FROM produtos;"
                    cursor.execute(query)
                    total = cursor.fetchone()[0]
                    cursor.close()
                    conn.close()
                    return total
                except mysql.connector.Error as err:
                    print(f"Erro no DAO: {err}")
                    return 0 # Retorna 0 em caso de erro

    def contar_categorias_ativas_DAO(self):
            """Conta o número total de categorias com status 'ativo'."""
            if conexao.banco_conectado()[0]:
                db_config = conexao.dados_db()
                try:
                    conn = mysql.connector.connect(**db_config)
                    cursor = conn.cursor()
                    
                    query = "SELECT COUNT(*) FROM categorias WHERE status = 'ATIVO';"
                    cursor.execute(query)
                    total = cursor.fetchone()[0]
                    cursor.close()
                    conn.close()
                    return total
                except mysql.connector.Error as err:
                    print(f"Erro no DAO: {err}")
                    return 0

    def contar_produtos_estoque_baixo_DAO(self):
            """Conta produtos com quantidade em estoque abaixo de um limite (ex: 10)."""
            if conexao.banco_conectado()[0]:
                db_config = conexao.dados_db()
                try:
                    conn = mysql.connector.connect(**db_config)
                    cursor = conn.cursor()
                    query = "SELECT COUNT(*) FROM produtos WHERE quantidade <= 10;"
                    cursor.execute(query)
                    total = cursor.fetchone()[0]
                    cursor.close()
                    conn.close()
                    return total
                except mysql.connector.Error as err:
                    print(f"Erro no DAO: {err}")
                    return 0
    
    ''' CRUD '''
    # Função para adicionar uma nova entrada ao banco de dados
    def add_entrada_DAO(self, produtoid, categoriaid, quantidade, data):
        if conexao.banco_conectado()[0]:
            db_config = conexao.dados_db()
            try:
                conn = mysql.connector.connect(**db_config)
                cursor = conn.cursor()
                query = "INSERT INTO entradas (produto_id, categoria_idE, quantidade, data_entrada) VALUES (%s, %s, %s, %s)"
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
    
    # Retorna todas as entradas encontradas no banco de dados e suas informações.    
    def visualizar_entradas_DAO(self):
        if conexao.banco_conectado()[0]:
            db_config = conexao.dados_db()
            try:
                conn = mysql.connector.connect(**db_config)
                cursor = conn.cursor(dictionary=True)
                query = """     SELECT
                                    e.*,
                                    c.nome AS nome_categoria,
                                    p.nome AS nome_produto
                                FROM
                                    entradas AS e
                                INNER JOIN
                                    categorias AS c ON e.categoria_idE = c.categoriaid
                                INNER JOIN
                                    produtos AS p ON e.produto_id = p.produtoid 
                    """
                cursor.execute(query)
                results = cursor.fetchall()
                cursor.close()
                conn.close()
                return results
            except mysql.connector.Error as err:
                print(f"Erro: {err}")
                return []
            