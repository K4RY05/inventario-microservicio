# app/__init__.py
from flask import Flask
from . import db


# 1. Crear la instancia global de la aplicación
app = Flask(__name__)


# 2. Registrar función para cerrar la base de datos
#    (close_db DEBE existir dentro de app/db.py)
app.teardown_appcontext(db.close_db)


# 3. Registrar rutas mediante Blueprint
from . import routes
app.register_blueprint(routes.bp)


# 4. (Opcional pero recomendado) Ejecutar init_db al iniciar la app
#    Solo si tienes una función init_db() en db.py
try:
    with app.app_context():
        if hasattr(db, "init_db"):
            db.init_db()
except Exception as e:
    print(f"Advertencia al inicializar la base de datos: {e}")
