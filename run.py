from flask import Flask
from app.services.routes import banking_bp

def create_app():
    app = Flask(__name__)
    app.secret_key= "banksim-secret-key"
    app.register_blueprint(banking_bp)
    return app

if __name__== "__main__":
    app= create_app()
    app.run(debug=True)
