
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
        description: Faltan datos obligatorios
      500:
        description: Error al registrar el producto
    """

    datos = request.get_json()

    if not datos or not all(
        campo in datos for campo in ["nombre", "id_categoria", "precio", "cantidad"]
    ):
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO productos (nombre, id_categoria, precio, cantidad)
            VALUES (%s, %s, %s, %s)
        """, (
            datos["nombre"],
            datos["id_categoria"],
            datos["precio"],
            datos["cantidad"]
        ))

        conexion.commit()
        return jsonify({"mensaje": "Producto registrado correctamente"}), 201

    except Error as error:
        conexion.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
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
    parameters:
      - name: id_producto
        in: path
        type: integer
        required: true
        description: Identificador del producto
    responses:
      200:
        description: Producto actualizado correctamente
      400:
        description: Faltan datos obligatorios
      404:
        description: Producto no encontrado
      500:
        description: Error al actualizar el producto
    """
    datos = request.get_json()

    if not datos or not all(
        campo in datos for campo in ["nombre", "id_categoria", "precio", "cantidad"]
    ):
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    conexion = obtener_conexion()

    if not conexion:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE productos
            SET nombre = %s, id_categoria = %s, precio = %s, cantidad = %s
            WHERE id_producto = %s
        """, (
            datos["nombre"],
            datos["id_categoria"],
            datos["precio"],
            datos["cantidad"],
            id_producto
        ))

        conexion.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Producto no encontrado o sin cambios"}), 404

        return jsonify({"mensaje": "Producto actualizado correctamente"}), 200

    except Error as error:
        conexion.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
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
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "DELETE FROM productos WHERE id_producto = %s",
            (id_producto,)
        )

        conexion.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Producto no encontrado"}), 404

        return jsonify({"mensaje": "Producto eliminado correctamente"}), 200

    except Error as error:
        conexion.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()
