from flask import Flask, jsonify
import hvac
import os

app = Flask(__name__)

def get_vault_secret(path, field):
    try:
        client = hvac.Client(
            url=os.environ.get('VAULT_ADDR', 'http://127.0.0.1:8200'),
            token=os.environ.get('VAULT_TOKEN')
        )
        secret = client.secrets.kv.read_secret_version(path=path)
        return secret['data']['data'][field]
    except Exception as e:
        return f"Error retrieving secret: {str(e)}"

@app.after_request
def add_security_headers(response):
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'self'"
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    response.headers['Cross-Origin-Opener-Policy'] = 'same-origin'
    response.headers['Cross-Origin-Resource-Policy'] = 'same-origin'
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.route("/")
def home():
    return "DevSecOps Pipeline is live!"

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/secret-demo")
def secret_demo():
    # Read secret from Vault instead of hardcoding
    db_password = get_vault_secret('myapp', 'db_password')
    return jsonify({
        "message": "Secret retrieved from Vault successfully",
        "db_password_length": len(db_password),
        "db_password_preview": db_password[:3] + "***"
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
