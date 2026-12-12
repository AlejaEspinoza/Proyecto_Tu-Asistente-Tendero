from flask import Blueprint, jsonify, request
from backend.app.database import obtener_conexion

proveedores_bp = Blueprint('proveedores', __name__)


# CONSULTAR TODOS LOS PROVEEDORES
@proveedores_bp.route('/api/proveedores', methods=['GET'])
def listar_proveedores():
    """
    Consultar todos los proveedores
    ---
    tags:
      - Proveedores
    responses:
      200:
        description: Lista de proveedores registrados
      500:
        description: Error al consultar los proveedores
    """
    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id_proveedor, nombre, telefono, correo, direccion
            FROM proveedores
            ORDER BY id_proveedor DESC
        """)

        proveedores = cursor.fetchall()
        return jsonify(proveedores), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()



# REGISTRAR UN PROVEEDOR
@proveedores_bp.route('/api/proveedores', methods=['POST'])
def crear_proveedor():
    """
    Registrar un proveedor
    ---
    tags:
      - Proveedores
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
          properties:
            nombre:
              type: string
              example: Distribuidora Central
            telefono:
              type: string
              example: "3001234567"
            correo:
              type: string
              example: proveedor@gmail.com
            direccion:
              type: string
              example: Bogotá
    responses:
      201:
        description: Proveedor registrado correctamente
      400:
        description: Datos inválidos o faltantes
      500:
        description: Error al registrar el proveedor
    """

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Se deben enviar los datos en formato JSON"
        }), 400

    nombre = datos.get('nombre')

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({
            "error": "El nombre del proveedor es obligatorio"
        }), 400

    telefono = datos.get('telefono')
    correo = datos.get('correo')
    direccion = datos.get('direccion')

    if any(
        valor is not None and not isinstance(valor, str)
        for valor in [telefono, correo, direccion]
    ):
        return jsonify({
            "error": "El teléfono, correo y dirección deben ser textos"
        }), 400

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
            INSERT INTO proveedores (nombre, telefono, correo, direccion)
            VALUES (%s, %s, %s, %s)
        """

        valores = (
            nombre.strip(),
            telefono.strip() if telefono else None,
            correo.strip() if correo else None,
            direccion.strip() if direccion else None
        )

        cursor.execute(sql, valores)
        conexion.commit()

        return jsonify({
            "mensaje": "Proveedor registrado correctamente",
            "id_proveedor": cursor.lastrowid
        }), 201

    except Exception:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible registrar el proveedor. Verifica los datos enviados."
        }), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()




# ACTUALIZAR UN PROVEEDOR
@proveedores_bp.route('/api/proveedores/<int:id_proveedor>', methods=['PUT'])
def actualizar_proveedor(id_proveedor):
    """
    Actualizar un proveedor
    ---
    tags:
      - Proveedores
    consumes:
      - application/json
    parameters:
      - name: id_proveedor
        in: path
        type: integer
        required: true
        description: Identificador del proveedor
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nombre
          properties:
            nombre:
              type: string
              example: Distribuidora Central
            telefono:
              type: string
              example: "3001234567"
            correo:
              type: string
              example: proveedor@gmail.com
            direccion:
              type: string
              example: Bogotá
    responses:
      200:
        description: Proveedor actualizado correctamente
      400:
        description: Datos inválidos o faltantes
      404:
        description: Proveedor no encontrado
      500:
        description: Error al actualizar el proveedor
    """

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Se deben enviar los datos en formato JSON"
        }), 400

    nombre = datos.get('nombre')

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({
            "error": "El nombre del proveedor es obligatorio"
        }), 400

    telefono = datos.get('telefono')
    correo = datos.get('correo')
    direccion = datos.get('direccion')

    if any(
        valor is not None and not isinstance(valor, str)
        for valor in [telefono, correo, direccion]
    ):
        return jsonify({
            "error": "El teléfono, correo y dirección deben ser textos"
        }), 400

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
            UPDATE proveedores
            SET nombre = %s, telefono = %s, correo = %s, direccion = %s
            WHERE id_proveedor = %s
        """

        valores = (
            nombre.strip(),
            telefono.strip() if telefono else None,
            correo.strip() if correo else None,
            direccion.strip() if direccion else None,
            id_proveedor
        )

        cursor.execute(sql, valores)

        if cursor.rowcount == 0:
            conexion.rollback()
            return jsonify({
                "error": "Proveedor no encontrado o sin cambios"
            }), 404

        conexion.commit()

        return jsonify({
            "mensaje": "Proveedor actualizado correctamente"
        }), 200

    except Exception:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible actualizar el proveedor. Verifica los datos enviados."
        }), 500

    finally:
        if cursor:
            cursor.close()
        conexion.close()



# ELIMINAR UN PROVEEDOR
@proveedores_bp.route('/api/proveedores/<int:id_proveedor>', methods=['DELETE'])
def eliminar_proveedor(id_proveedor):
    """
    Eliminar un proveedor
    ---
    tags:
      - Proveedores
    parameters:
      - name: id_proveedor
        in: path
        type: integer
        required: true
        description: Identificador del proveedor que se desea eliminar
    responses:
      200:
        description: Proveedor eliminado correctamente
      404:
        description: Proveedor no encontrado
      500:
        description: Error al eliminar el proveedor
    """
    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({"error": "No se pudo conectar con la base de datos"}), 500

    cursor = conexion.cursor()

    try:
        cursor.execute(
            "DELETE FROM proveedores WHERE id_proveedor = %s",
            (id_proveedor,)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Proveedor no encontrado"}), 404

        conexion.commit()

        return jsonify({"mensaje": "Proveedor eliminado correctamente"}), 200

    except Exception as error:
        conexion.rollback()
        return jsonify({
            "error": "No fue posible eliminar el proveedor. Puede estar relacionado con otros registros.",
            "detalle": str(error)
        }), 500

    finally:
        cursor.close()
        conexion.close()