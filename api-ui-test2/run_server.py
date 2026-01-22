from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Храним пользователей в памяти
users = []

# -----------------------------
# API: создать пользователя
# -----------------------------
@app.route("/api/users", methods=["POST"])
def create_user():
    data = request.json
    data["id"] = len(users) + 1
    users.append(data)
    return jsonify(data), 201

# -----------------------------
# UI: страница пользователей
# -----------------------------
@app.route("/users")
def users_page():
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Users</title></head>
    <body>
        <h1>Users List</h1>
        <table border="1">
            <thead>
                <tr><th>ID</th><th>Email</th><th>Name</th></tr>
            </thead>
            <tbody>
                {% for user in users %}
                <tr>
                    <td>{{ user.id }}</td>
                    <td>{{ user.email }}</td>
                    <td>{{ user.name }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </body>
    </html>
    """
    return render_template_string(html, users=users)

# -----------------------------
# Запуск сервера
# -----------------------------
if __name__ == "__main__":
    app.run(port=5000)