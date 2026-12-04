
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Hardcoded username
USERNAME = "admin"

# Hardcoded password
PASSWORD = "Admin@12345"

# Hash the hardcoded password
hashed_password = generate_password_hash(PASSWORD)


# Login API
@app.route('/login', methods=['POST'])
def login():

    # Get JSON data from request
    data = request.get_json(silent=True)

    # Check if request contains JSON
    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Invalid JSON request"
        }), 400

    # Get username and password
    username = data.get('username')
    password = data.get('password')

    # Check for missing credentials
    if not username or not password:
        return jsonify({
            "success": False,
            "message": "Username and password are required"
        }), 400

    # Verify username and password
    if username == USERNAME and check_password_hash(
        hashed_password, password
    ):

        return jsonify({
            "success": True,
            "message": "Login successful"
        }), 200

    else:
        return jsonify({
            "success": False,
            "message": "Invalid username or password"
        }), 401


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
