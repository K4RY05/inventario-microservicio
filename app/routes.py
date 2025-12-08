# app/routes.py
from flask import Blueprint, jsonify, request, render_template
from .db import get_db

bp = Blueprint('inventory', __name__, url_prefix='/')

# ----------------------
#   RUTA GUI (HTML)
# ----------------------
@bp.route('/', methods=['GET'])
def index():
    with get_db() as db:
        items = db.execute('SELECT * FROM items').fetchall()
        items_list = [dict(item) for item in items]
    return render_template('index.html', items=items_list)


# ----------------------
#   API CRUD COMPLETO
# ----------------------

# READ ALL
@bp.route('/api/items', methods=['GET'])
def get_items():
    with get_db() as db:
        items = db.execute('SELECT * FROM items').fetchall()
    return jsonify([dict(item) for item in items])


# READ ONE
@bp.route('/api/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    with get_db() as db:
        item = db.execute(
            'SELECT * FROM items WHERE id = ?', (item_id,)
        ).fetchone()

    if item is None:
        return jsonify({'error': 'Ítem no encontrado'}), 404

    return jsonify(dict(item))


# CREATE
@bp.route('/api/items', methods=['POST'])
def create_item():
    data = request.get_json()

    name = data.get('name')
    quantity = data.get('quantity')

    if not name or quantity is None:
        return jsonify({'error': 'Se requiere name y quantity'}), 400

    with get_db() as db:
        cursor = db.execute(
            'INSERT INTO items (name, quantity) VALUES (?, ?)',
            (name, int(quantity))
        )
        db.commit()
        new_id = cursor.lastrowid

    return jsonify({'message': 'Ítem creado', 'id': new_id}), 201


# UPDATE
@bp.route('/api/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.get_json()
    quantity = data.get('quantity')
    name = data.get('name')

    with get_db() as db:
        item = db.execute(
            'SELECT * FROM items WHERE id = ?', (item_id,)
        ).fetchone()

        if item is None:
            return jsonify({'error': 'Ítem no encontrado'}), 404

        db.execute(
            'UPDATE items SET name = ?, quantity = ? WHERE id = ?',
            (name if name else item['name'],
             quantity if quantity is not None else item['quantity'],
             item_id)
        )
        db.commit()

    return jsonify({'message': 'Ítem actualizado'}), 200


# DELETE
@bp.route('/api/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    with get_db() as db:
        item = db.execute(
            'SELECT * FROM items WHERE id = ?', (item_id,)
        ).fetchone()

        if item is None:
            return jsonify({'error': 'Ítem no encontrado'}), 404

        db.execute('DELETE FROM items WHERE id = ?', (item_id,))
        db.commit()

    return jsonify({'message': 'Ítem eliminado'}), 200
