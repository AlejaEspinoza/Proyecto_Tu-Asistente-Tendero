import os
from backend.app.routes.productos import productos_bp
from backend.app.routes.proveedores import proveedores_bp
from backend.app.routes.ventas import ventas_bp
from backend.app.routes.facturas import facturas_bp
from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger

app = Flask(__name__)
CORS(app)

swagger = Swagger(app)
app.register_blueprint(productos_bp)
app.register_blueprint(proveedores_bp)
app.register_blueprint(ventas_bp)
app.register_blueprint(facturas_bp)

@app.route('/', methods=['GET'])
def inicio():
    """
    Página principal de la API
    ---
    tags:
      - Inicio
    responses:
      200:
        description: Bienvenida a la API
    """
    return jsonify({
        "mensaje": "Bienvenido a la API de Tu Asistente Tendero",
        "estado": "Servidor funcionando correctamente"
    })


@app.route('/api/estado', methods=['GET'])
def estado():
    """
    Consultar estado del backend
    ---
    tags:
      - Estado del sistema
    responses:
      200:
        description: Estado actual del backend
    """
    return jsonify({
        "proyecto": "Tu Asistente Tendero",
        "backend": "Python Flask",
        "estado": "Activo"
    })


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=False
    )
