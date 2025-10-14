from flask import Blueprint, render_template, jsonify
from Model.conexaoDAO import ConexaoDAO
from Model.entradaDAO import EntradaDAO
from Model.saidaDAO import SaidaDAO


# Criação do blueprint
relatorio_blueprint = Blueprint('relatorio', __name__, template_folder='View')

# Criação de objetos que serão posteriormente utilizados
entradas_Obj = EntradaDAO()
saidas_Obj = SaidaDAO()
conexao = ConexaoDAO()

# Função responsável por carregar o template de relatórios:

#Comentado para utilizar depois

@relatorio_blueprint.route('/api/relatorios', methods=['GET', 'POST'])
def relatorios():
        if conexao.banco_conectado():
            results = entradas_Obj.visualizar_entradas_DAO() + saidas_Obj.visualizar_saidas_DAO()   # Informações sobre movimentações de estoque

            return jsonify(results)
        else:
            return "Erro na conexão com o banco de dados"
@relatorio_blueprint.route('/api/relatorio/resumo', methods=['GET'])
def resumo_relatorio():
        if not conexao.banco_conectado()[0]:
            return jsonify({"erro": "Erro na conexão com o banco de dados"}), 500

    # Chama os métodos do DAO para buscar cada informação
        total_produtos = entradas_Obj.contar_total_produtos_DAO()
        categorias_ativas = entradas_Obj.contar_categorias_ativas_DAO()
        produtos_estoque_baixo = entradas_Obj.contar_produtos_estoque_baixo_DAO()

        # Monta o JSON de resposta
        summary_data = {
            "total_produtos": total_produtos,
            "categorias_ativas": categorias_ativas,
            "produtos_estoque_baixo": produtos_estoque_baixo
        }
        return jsonify(summary_data)