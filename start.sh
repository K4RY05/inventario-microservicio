#!/bin/sh
echo "Ejecutando la inicialización de la base de datos..."
python3 - << 'EOF'
from app import db, app
with app.app_context():
    if hasattr(db, 'init_db'):
        db.init_db()
EOF

echo "Iniciando el servidor Gunicorn..."
exec gunicorn -b 0.0.0.0:5000 app:app
