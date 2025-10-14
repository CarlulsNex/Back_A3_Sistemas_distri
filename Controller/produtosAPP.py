from flask import Blueprint, jsonify, request
from flask_cors import CORS
from Model.categoriasDAO import CategoriaDAO
from Model.produtosDAO import ProdutoDAO
from Model.conexaoDAO import ConexaoDAO
from Model.entradaDAO import EntradaDAO
from Model.saidaDAO import SaidaDAO
from datetime import datetime

# Criação do blueprint
api_produtos_blueprint = Blueprint('api_produtos', __name__)
CORS(api_produtos_blueprint)

# Objetos DAO
categoria_Obj = CategoriaDAO()
produtos_Obj = ProdutoDAO()
entrada_Obj = EntradaDAO()
saida_Obj = SaidaDAO()
conexao = ConexaoDAO()

# Listar todos os produtos
@api_produtos_blueprint.route('/api/produtos', methods=['GET'])
def listar_produtos():
    # A verificação da conexão já é feita dentro da DAO
    produtos = produtos_Obj.visualizar_produtos_DAO()
    if produtos is not None:
        return jsonify(produtos)
    else:
        return jsonify({"Erro": "Erro na conexão com o banco de dados"}), 500

# Criar novo produto
@api_produtos_blueprint.route('/api/produto/criar', methods=['POST'])
def criar_produto():
    dados = request.get_json()
    nome = dados.get('nome')
    status = dados.get('status', '').upper()
    categoria_nome = dados.get('categoria')
    preco = dados.get('preco')
    qnt_min = dados.get('qnt_min')

    if not all([nome, status, categoria_nome, preco, qnt_min]):
        return jsonify({"Erro": "Todos os campos são obrigatórios"}), 400

    try:
        preco = float(str(preco).replace(',', '.'))
        qnt_min = int(qnt_min)
    except (ValueError, TypeError):
        return jsonify({"Erro": "Preço e Quantidade Mínima devem ser números válidos"}), 400

    # Verifica se o produto já existe
    lista_produtos = produtos_Obj.visualizar_produtos_DAO()
    if any(produto['nome'].lower() == nome.lower() for produto in lista_produtos):
        return jsonify({"Erro": "Produto já cadastrado"}), 400
    
    categoria_id = categoria_Obj.getCategoriaidDAO(categoria_nome)
    if not categoria_id:
        return jsonify({"Erro": "Categoria selecionada não existe"}), 400

    sucesso, mensagem, status_code = produtos_Obj.add_produto_DAO(nome, status, categoria_id, preco, qnt_min)
    if sucesso:
        return jsonify({"Mensagem": mensagem}), status_code
    else:
        return jsonify({"Erro": mensagem}), status_code

# Editar produto
@api_produtos_blueprint.route('/api/produto/editar', methods=['POST'])
def editar_produto():
    dados = request.get_json()
    produtoid = dados.get('produtoid')
    nome = dados.get('nome')
    status = dados.get('status', '').upper()
    categoria_nome = dados.get('categoria')
    preco = dados.get('preco')
    qnt_min = dados.get('qnt_min')

    if not all([produtoid, nome, status, categoria_nome, preco, qnt_min]):
        return jsonify({"Erro": "Todos os campos são obrigatórios"}), 400

    try:
        preco = float(str(preco).replace(',', '.'))
        qnt_min = int(qnt_min)
    except (ValueError, TypeError):
        return jsonify({"Erro": "Preço e Quantidade Mínima devem ser números válidos"}), 400

    categoria_id = categoria_Obj.getCategoriaidDAO(categoria_nome)
    if not categoria_id:
        return jsonify({"Erro": "Categoria selecionada não existe"}), 400

    sucesso, mensagem, status_code = produtos_Obj.editar_produto_DAO(nome, status, categoria_id, preco, qnt_min, produtoid)
    if sucesso:
        return jsonify({"Mensagem": mensagem}), status_code
    else:
        return jsonify({"Erro": mensagem}), status_code

# Mover produto (entrada ou saída)
@api_produtos_blueprint.route('/api/produto/mover', methods=['POST'])
def mover_produto():
    dados = request.get_json()
    produtoid = dados.get('produtoid')
    tipo = dados.get('tipo')  # Entrada ou Saida
    quantidade = dados.get('quantidade')

    if not all([produtoid, tipo, quantidade]):
        return jsonify({"Erro": "Todos os campos são obrigatórios"}), 400

    try:
        quantidade = int(quantidade)
        if quantidade <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return jsonify({"Erro": "Quantidade inválida"}), 400

    quantidade_atual = produtos_Obj.getQuantidadeDAO(produtoid)
    categoria_id = produtos_Obj.getCategoriaDAO(produtoid)

    if tipo.upper() == "SAIDA":
        if quantidade > quantidade_atual:
            return jsonify({"Erro": "Quantidade solicitada excede o estoque disponível"}), 400
        nova_qnt = quantidade_atual - quantidade
        resultado = produtos_Obj.setQuantidadeDAO(produtoid, nova_qnt)
        if resultado and resultado[0]:
            saida_Obj.add_saida_DAO(produtoid, categoria_id, quantidade, datetime.now().strftime('%Y-%m-%d'))
            return jsonify({"Mensagem": "Saída registrada com sucesso"}), 200

    elif tipo.upper() == "ENTRADA":
        nova_qnt = quantidade_atual + quantidade
        resultado = produtos_Obj.setQuantidadeDAO(produtoid, nova_qnt)
        if resultado and resultado[0]:
            entrada_Obj.add_entrada_DAO(produtoid, categoria_id, quantidade, datetime.now().strftime('%Y-%m-%d'))
            return jsonify({"Mensagem": "Entrada registrada com sucesso"}), 200

    return jsonify({"Erro": "Erro ao mover produto"}), 500

# Alterar status do produto
@api_produtos_blueprint.route('/api/produto/alterar_status', methods=['POST'])
def alterar_status_produto():
    dados = request.get_json()
    produtoid = dados.get('produtoid')

    if not produtoid:
        return jsonify({"Erro": "Produto não informado"}), 400

    status_atual = produtos_Obj.getStatusDAO(produtoid)
    novo_status = "INATIVO" if status_atual.upper() == "ATIVO" else "ATIVO"

    resultado = produtos_Obj.setStatusDAO(produtoid, novo_status)
    if resultado and resultado[0]:
        return jsonify({"Mensagem": f"Status do produto alterado para {novo_status}"}), 200
    else:
        return jsonify({"Erro": "Erro ao alterar o status"}), 500

# Rota para buscar categorias, que é usada pelo JS para popular os selects
@api_produtos_blueprint.route('/api/categorias', methods=['GET'])
def listar_categorias():
    categorias = categoria_Obj.visualizarCategoriaDAO()
    if categorias is not None:
        return jsonify(categorias)
    else:
        return jsonify({"Erro": "Erro ao buscar categorias"}), 500