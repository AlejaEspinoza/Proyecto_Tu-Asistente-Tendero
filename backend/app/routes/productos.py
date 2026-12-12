
from flask import Blueprint, request, jsonify
from backend.app.database import obtener_conexion
from mysql.connector import Error

productos_bp = Blueprint("productos", __name__)

# CONSULTAR CATEGORÍAS
@productos_bp.route("/api/categorias", methods=["GET"])
def listar_categorias():
    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM categorias ORDER BY nombre")
        categorias = cursor.fetchall()

        return jsonify(categorias), 200

    except Error as error:
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()



# CONSULTAR TODOS LOS PRODUCTOS
@productos_bp.route("/api/productos", methods=["GET"])
def listar_productos():
    """
    Consultar todos los productos
    ---
    tags:
      - Productos
    responses:
      200:
        description: Lista de productos registrados
      500:
        description: Error al consultar los productos
    """
    
    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.id_producto, p.nombre, p.id_categoria,
                   c.nombre AS categoria, p.precio, p.cantidad
            FROM productos p
            INNER JOIN categorias c
                ON p.id_categoria = c.id_categoria
            ORDER BY p.id_producto DESC
        """)

        productos = cursor.fetchall()
        return jsonify(productos), 200

    except Error as error:
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()


# REGISTRAR UN PRODUCTO
@productos_bp.route("/api/productos", methods=["POST"])

def crear_producto():
    """
    Registrar un producto
    ---
    tags:
      - Productos
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nombre
            - id_categoria
            - precio
            - cantidad
          properties:
            nombre:
              type: string
              example: Arroz Diana 500g
            id_categoria:
              type: integer
              example: 1
            precio:
              type: number
              example: 2500
            cantidad:
              type: integer
              example: 20
    responses:
      201:
        description: Producto registrado correctamente
      400:
        description: Datos inválidos o faltantes
      500:
        description: Error al registrar el producto
    """

    import math

    datos = request.get_json()

    if not isinstance(datos, dict):
        return jsonify({"error": "Se deben enviar los datos en formato JSON"}), 400

    campos_obligatorios = ["nombre", "id_categoria", "precio", "cantidad"]

    if not all(campo in datos for campo in campos_obligatorios):
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    nombre = datos["nombre"]

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({"error": "El nombre del producto no puede estar vacío"}), 400

    try:
        id_categoria = int(datos["id_categoria"])
        precio = float(datos["precio"])
        cantidad = int(datos["cantidad"])

        if isinstance(datos["id_categoria"], bool) or id_categoria <= 0:
            raise ValueError()

        if isinstance(datos["cantidad"], bool) or cantidad < 0:
            raise ValueError()

        if isinstance(datos["precio"], bool) or precio < 0:
            raise ValueError()

        if not math.isfinite(precio):
            raise ValueError()

    except (ValueError, TypeError, OverflowError):
        return jsonify({
            "error": "La categoría, el precio o la cantidad tienen valores inválidos"
        }), 400

    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos (nombre, id_categoria, precio, cantidad)
            VALUES (%s, %s, %s, %s)
        """, (
            nombre.strip(),
            id_categoria,
            precio,
            cantidad
        ))

        conexion.commit()

        return jsonify({
            "mensaje": "Producto registrado correctamente"
        }), 201

    except Error:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible registrar el producto. Verifica los datos enviados."
        }), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()

# EDITAR UN PRODUCTO
@productos_bp.route("/api/productos/<int:id_producto>", methods=["PUT"])

def actualizar_producto(id_producto):
    """
    Actualizar un producto
    ---
    tags:
      - Productos
    consumes:
      - application/json
    parameters:
      - in: path
        name: id_producto
        type: integer
        required: true
        description: Identificador del producto
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nombre
            - id_categoria
            - precio
            - cantidad
          properties:
            nombre:
              type: string
              example: Arroz Diana 500g
            id_categoria:
              type: integer
              example: 1
            precio:
              type: number
              example: 2500
            cantidad:
              type: integer
              example: 20
    responses:
      200:
        description: Producto actualizado correctamente
      400:
        description: Datos inválidos o faltantes
      404:
        description: Producto no encontrado
      500:
        description: Error al actualizar el producto
    """


    import math

    datos = request.get_json()

    if not isinstance(datos, dict):
        return jsonify({"error": "Se deben enviar los datos en formato JSON"}), 400

    campos_obligatorios = ["nombre", "id_categoria", "precio", "cantidad"]

    if not all(campo in datos for campo in campos_obligatorios):
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    nombre = datos["nombre"]

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({"error": "El nombre del producto no puede estar vacío"}), 400

    try:
        id_categoria = int(datos["id_categoria"])
        precio = float(datos["precio"])
        cantidad = int(datos["cantidad"])

        if isinstance(datos["id_categoria"], bool) or id_categoria <= 0:
            raise ValueError()

        if isinstance(datos["cantidad"], bool) or cantidad < 0:
            raise ValueError()

        if isinstance(datos["precio"], bool) or precio < 0:
            raise ValueError()

        if not math.isfinite(precio):
            raise ValueError()

    except (ValueError, TypeError, OverflowError):
        return jsonify({
            "error": "La categoría, el precio o la cantidad tienen valores inválidos"
        }), 400

    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET nombre = %s, id_categoria = %s, precio = %s, cantidad = %s
            WHERE id_producto = %s
        """, (
            nombre.strip(),
            id_categoria,
            precio,
            cantidad,
            id_producto
        ))

        if cursor.rowcount == 0:
            conexion.rollback()
            return jsonify({"error": "Producto no encontrado o sin cambios"}), 404

        conexion.commit()

        return jsonify({
            "mensaje": "Producto actualizado correctamente"
        }), 200

    except Error:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible actualizar el producto. Verifica los datos enviados."
        }), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()


# ELIMINAR UN PRODUCTO
@productos_bp.route("/api/productos/<int:id_producto>", methods=["DELETE"])

def eliminar_producto(id_producto):
    """
    Eliminar un producto
    ---
    tags:
      - Productos
    parameters:
      - name: id_producto
        in: path
        type: integer
        required: true
        description: Identificador del producto que se desea eliminar
    responses:
      200:
        description: Producto eliminado correctamente
      404:
        description: Producto no encontrado
      500:
        description: Error al eliminar el producto
    """

    conexion = obtener_conexion()

    if not conexion:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "DELETE FROM productos WHERE id_producto = %s",
            (id_producto,)
        )

        if cursor.rowcount == 0:
            conexion.rollback()
            return jsonify({
                "error": "Producto no encontrado"
            }), 404

        conexion.commit()

        return jsonify({
            "mensaje": "Producto eliminado correctamente"
        }), 200

    except Error:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible eliminar el producto. Puede estar relacionado con otros registros."
        }), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()
