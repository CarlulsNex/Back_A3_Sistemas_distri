from flask import Blueprint, jsonify, request
from flask_cors import CORS
from Model.categoriasDAO import CategoriaDAO
from Model.produtosDAO import ProdutoDAO
from Model.conexaoDAO import ConexaoDAO


# Criação do blueprint
categorias_blueprint = Blueprint('categorias', __name__,)
CORS(categorias_blueprint)

# Criação de objetos que serão posteriormente utilizados
categoria_Obj = CategoriaDAO()
produtos_Obj = ProdutoDAO()
conexao = ConexaoDAO()

# Função responsável por carregar o template de categorias:      
@categorias_blueprint.route('/api/categorias', methods=['GET'])
def categorias():
    results = categoria_Obj.visualizarCategoriaDAO()
    if results is not None:
        return jsonify(results) #Vai vir um Json se God quiser!!!
    else:
        return jsonify({"Erro: Nenhuma Categoria Localizada"}), 500 #Se der erro...

# Função responsável pela adição de uma nova categoria
@categorias_blueprint.route('/api/categoria/criar', methods=['POST'])
def add_categoria():
    dados = request.get_json()
    
    if not dados:
        return jsonify({"Erro":"Nome e Status são obrigatórios"}), 400
    
    nome =dados.get('nome')
    status = dados.get('status')

    if not nome or not status:
        return({"Erro":"Nome e Status são obrigatórios"})
    status_maiusculo = status.upper()
    
    sucesso, mensagem, status_code = categoria_Obj.adicionarCategoriaDAO(nome, status_maiusculo)


    if sucesso:
            return jsonify({"Mensagem": "Categoria adicionada com sucesso"}), 201
    else:
        return jsonify({"Erro":"erro ao adicionar Categoria"}),500

    

# Função para editar categoria
@categorias_blueprint.route('/api/categoria/editar', methods=['POST'])
def editar_categoria():
    dados = request.get_json()
    nome = dados.get('nome')
    print(f"DADOS RECEBIDOS DO FRONT-END: {dados}") 
    categoriaid = dados.get('editCategoriaId')

    status_recebido= dados.get('editStatus')
    status = None
    if status_recebido:
        status = status_recebido.upper()
    if not nome or not status or not categoriaid:
        return jsonify({"Erro":"Nome e Status São obrigatórios"}), 400
    sucesso, mensagem, status_code = categoria_Obj.editarcategoriaDAO(nome, status,categoriaid)


    if sucesso:
        return jsonify({"Mensagem": "Categoria Modificada com sucesso"}), 200
    else:
        return jsonify({"Erro":"erro ao Modificar  Categoria"}),500
# Função para alterar o status da categoria
@categorias_blueprint.route('/api/categoria/alt_status', methods=['POST'])
def alterar_StatusCategoria():
        dados = request.get_json()
        status_recebidos= dados.get('status')
        categoriaid = dados.get('categoriaid')

        if not status_recebidos or not categoriaid:
            return jsonify({"Mensage": "Categoria não encontrada"})
        
        if status_recebidos: 
            status = status_recebidos.upper()
        sucesso,mensagem,status_code = categoria_Obj.setStatusDAO(categoriaid,status)

        if sucesso:
            return jsonify({"Mensagem": "Status da Categoria Modificada com sucesso"}), 200
        else:
            return jsonify({"Erro":"erro ao Modificar Status da Categoria"}),500