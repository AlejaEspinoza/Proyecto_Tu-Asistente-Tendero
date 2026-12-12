
from flask import Blueprint, jsonify, request
from backend.app.database import obtener_conexion

ventas_bp = Blueprint('ventas', __name__)


# CONSULTAR TODAS LAS VENTAS
@ventas_bp.route('/api/ventas', methods=['GET'])
def listar_ventas():
    """
    Consultar todas las ventas
    ---
    tags:
      - Ventas
    responses:
      200:
        description: Lista de ventas registradas
      500:
        description: Error al consultar las ventas
    """
    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                id_venta,
                fecha_venta,
                total,
                estado,
                cliente_nombre,
                documento_cliente,
                telefono_cliente
            FROM ventas
            ORDER BY id_venta DESC
        """)

        ventas = cursor.fetchall()
        return jsonify(ventas), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()


# REGISTRAR UNA VENTA
@ventas_bp.route('/api/ventas', methods=['POST'])
def crear_venta():
    """
    Registrar una venta
    ---
    tags:
      - Ventas
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - productos
          properties:
            cliente_nombre:
              type: string
              example: Laura Martínez
            documento_cliente:
              type: string
              example: "1023456789"
            telefono_cliente:
              type: string
              example: "3001234567"
            productos:
              type: array
              items:
                type: object
                properties:
                  id_producto:
                    type: integer
                    example: 1
                  cantidad:
                    type: integer
                    example: 2
    responses:
      201:
        description: Venta registrada correctamente
      400:
        description: Datos inválidos o inventario insuficiente
      404:
        description: Producto no encontrado
      500:
        description: Error al registrar la venta
    """
    datos = request.get_json()

    if not isinstance(datos, dict):
        return jsonify({"error": "Los datos deben enviarse en formato JSON"}), 400

    productos = datos.get('productos')

    if not isinstance(productos, list) or not productos:
        return jsonify({"error": "Debes agregar productos a la venta"}), 400

    # Datos del cliente
    cliente_nombre = datos.get('cliente_nombre', '').strip() or None
    documento_cliente = datos.get('documento_cliente', '').strip() or None
    telefono_cliente = datos.get('telefono_cliente', '').strip() or None

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        total = 0
        productos_validados = []

        # VALIDAR PRODUCTOS Y EXISTENCIAS
        for item in datos['productos']:
            id_producto = item.get('id_producto')
            cantidad = item.get('cantidad')

            if (
                not isinstance(id_producto, int)
                or isinstance(id_producto, bool)
                or not isinstance(cantidad, int)
                or isinstance(cantidad, bool)
                or cantidad <= 0
            ):
                conexion.rollback()
                return jsonify({"error": "Producto o cantidad no válidos"}), 400

            cursor.execute("""
                SELECT id_producto, nombre, precio, cantidad
                FROM productos
                WHERE id_producto = %s
                FOR UPDATE
            """, (id_producto,))

            producto = cursor.fetchone()

            if producto is None:
                conexion.rollback()
                return jsonify({"error": "Uno de los productos no existe"}), 404

            if producto['cantidad'] < cantidad:
                conexion.rollback()
                return jsonify({
                    "error": f"Stock insuficiente para {producto['nombre']}",
                    "disponible": producto['cantidad']
                }), 400

            precio = float(producto['precio'])
            subtotal = precio * cantidad
            total += subtotal

            productos_validados.append({
                "id_producto": id_producto,
                "cantidad": cantidad,
                "precio": precio,
                "subtotal": subtotal
            })

        # CREAR LA VENTA CON LOS DATOS DEL CLIENTE
        cursor.execute("""
            INSERT INTO ventas (
                total,
                estado,
                cliente_nombre,
                documento_cliente,
                telefono_cliente
            )
            VALUES (%s, %s, %s, %s, %s)
        """, (
            total,
            'Completada',
            cliente_nombre,
            documento_cliente,
            telefono_cliente
        ))

        id_venta = cursor.lastrowid

        # GUARDAR DETALLE Y DESCONTAR INVENTARIO
        for item in productos_validados:
            cursor.execute("""
                INSERT INTO detalle_ventas (
                    id_venta,
                    id_producto,
                    cantidad,
                    precio_unitario,
                    subtotal
                )
                VALUES (%s, %s, %s, %s, %s)
            """, (
                id_venta,
                item['id_producto'],
                item['cantidad'],
                item['precio'],
                item['subtotal']
            ))

            cursor.execute("""
                UPDATE productos
                SET cantidad = cantidad - %s
                WHERE id_producto = %s
            """, (
                item['cantidad'],
                item['id_producto']
            ))

        # CONFIRMAR TODAS LAS OPERACIONES
        conexion.commit()

        return jsonify({
            "mensaje": "Venta registrada correctamente",
            "id_venta": id_venta,
            "total": total,
            "cliente_nombre": cliente_nombre,
            "documento_cliente": documento_cliente,
            "telefono_cliente": telefono_cliente
        }), 201

    except Exception as error:
        conexion.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()
