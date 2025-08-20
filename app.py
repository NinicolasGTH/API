from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "nome": "Alice", "email": "nu@gmail.com"},
    {"id": 2, "nome": "Bob", "email": "mp@gmail.com"},
    {"id": 3, "nome": "Charlie", "email": "nicolas@gmail.com"}
]
current_id = 4

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

@app.route('/users', methods=['POST'])
def create_user():
    global current_id
    data = request.get_json()
    if not data or not data.get("nome") or not data.get("email"):
        return jsonify({"erro": "Nome and email são necessários"}), 400
    new_user = {"id": current_id, "nome": data["nome"], "email": data["email"]}
    users.append(new_user)
    current_id += 1
    return jsonify(new_user), 201

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    return jsonify(user), 200

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    if not data:
        return jsonify({"erro": "Dados necessários"}), 400
    if "nome" in data:
        user["nome"] = data["nome"]
    if "email" in data:
        user["email"] = data["email"]
    return jsonify(user), 200

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    users = [u for u in users if u["id"] != user_id]
    return jsonify({"mensagem": "Usuário deletado com sucesso"}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({"erro": "Recurso não encontrado"}), 404
@app.errorhandler(500)
def internal_error(error):
    return jsonify({"erro": "Erro interno do servidor"}), 500

    
if __name__ == '__main__':
    app.run(debug=True)



