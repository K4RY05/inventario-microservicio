# app/__init__.py
from flask import Flask

def create_app():
    """Crea y configura la aplicación Flask."""
    app = Flask(__name__)
    
    # Importa y registra las rutas
    from . import routes
    app.register_blueprint(routes.bp)
    
    return app