from flask import Blueprint, jsonify, request
from app.models.usuario import LoginPlayLoad #importa os dados para a modelagem do login
from pydantic import ValidationError #para validar quaisquer erros que sejam cometidos no login
from app import db
from bson import ObjectId #converte a string em id no mongo
from app.models.produtos import *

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
    try:
        dado_bruto = request.get_json()
        dados_usuario = LoginPlayLoad(**dado_bruto)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception as e:
        return jsonify({"error":"erro na requisição dos dados"}), 500
    
    if dados_usuario.username == 'admin' and dados_usuario.password == 123:
        return jsonify({"mensagem":"login bem sucedido!"})
    else:
        return jsonify({"mensagem":"credenciais inválida."})
 


#2
@main_bp.route('/produtos', methods=['GET'])
def get_produtos():
    produtos_cursor = db.produtos.find({})
    lista_produtos = [productDBmodel(**product).model_dump(by_alias=True, exclude_none=True) for product in produtos_cursor]
    return jsonify(lista_produtos)

#3
@main_bp.route('/produtos', methods=['POST'])
def criar_produto():
    return jsonify({"mensagem":"criar produto"})

#4
@main_bp.route('/produtos/<string:produto_id>', methods=['GET'])
def visualizar_produto(produto_id):
    try:
        oid =  ObjectId(produto_id)
    except Exception as e:
        return jsonify({"Error": f"Erro ao transformar o {produto_id} em ObjectID: {e}"})
    
    Product = db.produtos.find_one({'_id': oid})
    print('Produto Encontrado:' Product)
    if Product:
        modelo_produto = productDBmodel(**Product).model_dump(by_alias=True, exclude_none=True)
        return jsonify(modelo_produto)
    else:
        return jsonify({"Error": f"Produto com o id: {produto_id} - não encontrado"})

#5
@main_bp.route('/produtos/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    return jsonify({"mensagem":"atualizar produto{produto_id}"})

#6
@main_bp.route('/produto/<int:produto_id>', methods=['DELETE'])
def deletar_produto(produto_id):
    return jsonify({"mensagem":"deletar_produto{produto_id}"})

#7
@main_bp.route('/produtos/upload', methods=['POST'])
def upload_produtos():
    return jsonify({"mensagem":"rota para upload de arquivos"})



    
