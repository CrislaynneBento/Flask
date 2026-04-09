from flask import Blueprint, jsonify

#1-SISTEMA DEVE PERMITIR QUE O USUÁRIO SE AUTENTIQUE PARA OBTER UM TOKEN
#2-SISTEMA DEVE PERMITIR LISTAGEM DE TODOS OS PRODUTOS
#3-SISTEMA DEVE PERMITIR A CRIAÇÃO DE UM NOVO PRODUTO
#4-SISTEMA DEVE PERMITIR A VISUALIZAÇÃO DOS DETALHES EM UM UNICO PRODUTO
#5-SISTEMA DEVE PERMITIR A ATUALIZAÇÃO DE UM UNICO PRODUTO
#6-SISTEMA DEVE PERMITIR A DELECAO DE UM PRODUTO E PRODUTO EXISTENTE
#7-SISTEMA DEVE PERMITIR A IMPORTACAO DE VENDAS ATRAVÉS DE UM ARQUIVO(UPLOAD)


main_bp = Blueprint('main_bp', __name__)

@main_bp.route('/')
def index():
    return jsonify({"message":"Bem vindo ao StyleSync"})

#1
@main_bp.route('/login', methods=['POST'])
def login():
    return jsonify({"mensagem":"login"})

#2
@main_bp.route('/produtos', methods=['GET'])
def get_produtos():
    return jsonify({"mensagem":"visualizar produtos"})

#3
@main_bp.route('/produtos', methods=['POST'])
def criar_produto():
    return jsonify({"mensagem":"criar produto"})

#4
@main_bp.route('/produtos/<int:produto_id>', methods=['POST'])
def editar_produto(produto_id):
    return jsonify({"mensagem":"editar produto{produto_id}"})

#5
@main_bp.route('produtos/<int:produto_id', methods=['PUT'])
def atualizar_produto(produto_id):
    return jsonify({"mensagem":"atualizar produto{produto_id}"})

@main_bp.route('produto/<int:produto_id', methods=['DELETE'])
def deletar_produto(produto_id):
    return jsonify({"mensagem":"deletar_produto{produto_id}"})

@main_bp.route('produtos/upload', methods=['POST'])
def upload_produtos():
    return jsonify({"mensagem":"rota para upload de arquivos"})

    
