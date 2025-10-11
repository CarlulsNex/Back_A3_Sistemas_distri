from flask import Flask, jsonify 
from flask_cors import CORS   
from Controller.produtosAPP import api_produtos_blueprint 
from Controller.categoriasAPP import categorias_blueprint
from Controller.relatoriosAPP import relatorio_blueprint

##Inicializa o app Flask
app = Flask(__name__)

CORS(app)
# Registra os blueprints
app.register_blueprint(api_produtos_blueprint)
app.register_blueprint(categorias_blueprint)
app.register_blueprint(relatorio_blueprint)

@app.route('/')
def index():
    # Redireciona para a rota de produtos do Blueprint
    return jsonify({
        "Status":"Online", 
        "Mensagem":"Bem-vindo API online"
        })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
