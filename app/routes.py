# app/routes.py
from flask import Blueprint, jsonify, request, render_template
from .db import get_db

# Crea un Blueprint para organizar las rutas
bp = Blueprint('inventory', __name__, url_prefix='/')

# --- Rutas de la API (JSON) ---

@bp.route('/api/items', methods=['GET'])
def get_items():
    """Endpoint para obtener la lista completa de ítems."""
    with get_db() as db:
        items = db.execute('SELECT * FROM items').fetchall()
        # Convierte las filas a diccionarios para serializar a JSON
        items_list = [dict(item) for item in items]
    return jsonify(items_list)

@bp.route('/api/update/<int:item_id>', methods=['POST'])
def update_item(item_id):
    """Endpoint para actualizar la cantidad de un ítem por ID."""
    data = request.get_json()
    new_quantity = data.get('quantity')

    if new_quantity is None or not isinstance(new_quantity, int):
        return jsonify({'error': 'La cantidad debe ser un número entero.'}), 400

    with get_db() as db:
        db.execute(
            'UPDATE items SET quantity = ? WHERE id = ?',
            (new_quantity, item_id)
        )
        db.commit()
        item = db.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()
        
        if item is None:
            return jsonify({'message': f'Ítem con ID {item_id} no encontrado.'}), 404
            
        return jsonify({'message': 'Ítem actualizado exitosamente', 'item': dict(item)}), 200

# --- Ruta de la GUI (HTML) ---

@bp.route('/', methods=['GET'])
def index():
    """Ruta para la interfaz gráfica sencilla (GUI)."""
    with get_db() as db:
        items = db.execute('SELECT * FROM items').fetchall()
        items_list = [dict(item) for item in items]
    
    # Renderiza la plantilla HTML, pasando los datos del inventario
    return render_template('index.html', items=items_list)