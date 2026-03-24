from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory user store
USERS = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]
_next_id = 3


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(USERS)


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in USERS if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route("/users", methods=["POST"])
def create_user():
    global _next_id
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "name and email are required"}), 400
    user = {"id": _next_id, "name": data["name"], "email": data["email"]}
    _next_id += 1
    USERS.append(user)
    return jsonify(user), 201


if __name__ == "__main__":
    app.run(debug=True)
