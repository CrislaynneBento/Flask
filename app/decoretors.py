from functools import wraps #fundamental para criação de decorators bem comportados copiando os metadados da função original para a função decorada
from flask import request, jsonify, current_app
import jwt

def token_required(f):
    @wraps
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            auto_reader = request.headers['Authorization']
            try:
                token =  auto_reader.split(' ')[1]
            except IndexError:
                return jsonify({'message' : 'token mal formado'})
        if not token: 
            return jsonif('error':'token não encontrado')
        

        try: 
            data = jwt.decote(token, current_app.config['SECRET_KEY'])
        except jwt.ExpiredSignatureError: 
            return jsonify({'error':'Token Expirado'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error':'Token Inválido'}), 401

        return f(data, *args, **kwargs)
    return decorated
