
from flask import Blueprint, jsonify, request, send_file
from backend.app.database import obtener_conexion

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER


facturas_bp = Blueprint('facturas', __name__)


# ==========================================
# CONSULTAR TODAS LAS FACTURAS
# ==========================================

@facturas_bp.route('/api/facturas', methods=['GET'])
def obtener_facturas():
    """
    Consultar todas las facturas
    ---
    tags:
      - Facturas
    responses:
      200:
        description: Lista de facturas registradas
      500:
        description: Error al consultar las facturas
    """

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                id_factura,
                id_venta,
                numero_factura,
                fecha_emision,
                total,
                estado
            FROM facturas
            ORDER BY id_factura DESC
        """)

        facturas = cursor.fetchall()

        return jsonify(facturas), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()


# ==========================================
# CREAR UNA FACTURA
# ==========================================

@facturas_bp.route('/api/facturas', methods=['POST'])
def crear_factura():
    """
    Crear una factura
    ---
    tags:
      - Facturas
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - id_venta
          properties:
            id_venta:
              type: integer
              example: 2
    responses:
      201:
        description: Factura generada correctamente
      400:
        description: Datos inválidos o la venta ya tiene factura
      404:
        description: La venta no existe
      500:
        description: Error al generar la factura
    """

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        datos = request.get_json()

        if not datos or not datos.get('id_venta'):
            return jsonify({
                "error": "Debes seleccionar una venta"
            }), 400

        id_venta = int(datos['id_venta'])

        # VERIFICAR QUE LA VENTA EXISTA
        cursor.execute("""
            SELECT id_venta, total
            FROM ventas
            WHERE id_venta = %s
        """, (id_venta,))

        venta = cursor.fetchone()

        if venta is None:
            return jsonify({"error": "La venta no existe"}), 404

        # VERIFICAR SI YA TIENE FACTURA
        cursor.execute("""
            SELECT id_factura
            FROM facturas
            WHERE id_venta = %s
        """, (id_venta,))

        factura_existente = cursor.fetchone()

        if factura_existente:
            return jsonify({
                "error": "Esta venta ya tiene una factura"
            }), 400

        numero_factura = f"FAC-{id_venta:06d}"

        # REGISTRAR FACTURA
        cursor.execute("""
            INSERT INTO facturas (
                id_venta,
                numero_factura,
                total,
                estado
            )
            VALUES (%s, %s, %s, %s)
        """, (
            id_venta,
            numero_factura,
            venta['total'],
            'Emitida'
        ))

        id_factura = cursor.lastrowid

        conexion.commit()

        return jsonify({
            "mensaje": "Factura generada correctamente",
            "id_factura": id_factura,
            "id_venta": id_venta,
            "numero_factura": numero_factura,
            "total": float(venta['total']),
            "estado": "Emitida"
        }), 201

    except Exception as error:
        conexion.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()


# ==========================================
# GENERAR FACTURA EN PDF
# ==========================================

@facturas_bp.route(
    '/api/facturas/<int:id_factura>/pdf',
    methods=['GET']
)
def generar_factura_pdf(id_factura):
    """
    Descargar factura en formato PDF
    ---
    tags:
      - Facturas
    produces:
      - application/pdf
    parameters:
      - name: id_factura
        in: path
        type: integer
        required: true
        description: Identificador de la factura
    responses:
      200:
        description: Archivo PDF generado correctamente
      404:
        description: Factura no encontrada
      500:
        description: Error al generar el PDF
    """

    conexion = obtener_conexion()

    if conexion is None:
        return jsonify({
            "error": "No se pudo conectar con la base de datos"
        }), 500

    cursor = conexion.cursor(dictionary=True)

    try:
        # CONSULTAR FACTURA Y DATOS DEL CLIENTE
        cursor.execute("""
            SELECT
                f.id_factura,
                f.numero_factura,
                f.fecha_emision,
                f.total,
                f.estado,
                f.id_venta,
                v.cliente_nombre,
                v.documento_cliente,
                v.telefono_cliente
            FROM facturas f
            INNER JOIN ventas v
                ON f.id_venta = v.id_venta
            WHERE f.id_factura = %s
        """, (id_factura,))

        factura = cursor.fetchone()

        if factura is None:
            return jsonify({
                "error": "Factura no encontrada"
            }), 404

        # CONSULTAR PRODUCTOS DE LA VENTA
        cursor.execute("""
            SELECT
                p.nombre,
                dv.cantidad,
                dv.precio_unitario,
                dv.subtotal
            FROM detalle_ventas dv
            INNER JOIN productos p
                ON dv.id_producto = p.id_producto
            WHERE dv.id_venta = %s
        """, (factura['id_venta'],))

        productos = cursor.fetchall()

        # CREAR DOCUMENTO PDF
        archivo = BytesIO()

        documento = SimpleDocTemplate(
            archivo,
            pagesize=letter,
            rightMargin=45,
            leftMargin=45,
            topMargin=45,
            bottomMargin=45
        )

        estilos = getSampleStyleSheet()
        elementos = []

        # ENCABEZADO DE LA TIENDA
        titulo = estilos['Title']
        titulo.alignment = TA_CENTER
        titulo.textColor = colors.HexColor('#6A4E42')

        elementos.append(
            Paragraph("TIENDA LAS TRES RRR", titulo)
        )

        subtitulo = estilos['Normal']
        subtitulo.alignment = TA_CENTER

        elementos.append(
            Paragraph("Tu tienda de confianza", subtitulo)
        )

        elementos.append(Spacer(1, 10))

        # DATOS DE LA TIENDA
        elementos.append(
            Paragraph(
                "<b>NIT:</b> 901.456.789-2",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                "<b>Dirección:</b> Calle 27 Sur # 10-25, Bogotá D. C.",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                "<b>Teléfono:</b> 310 456 7890",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                "<b>Correo:</b> lastresrrr@gmail.com",
                estilos['Normal']
            )
        )

        elementos.append(Spacer(1, 20))

        # INFORMACIÓN DE LA FACTURA
        elementos.append(
            Paragraph(
                "<b>FACTURA DE VENTA</b>",
                estilos['Heading2']
            )
        )

        elementos.append(Spacer(1, 10))

        fecha = factura['fecha_emision'].strftime(
            '%d/%m/%Y %H:%M'
        )

        elementos.append(
            Paragraph(
                f"<b>Número:</b> {factura['numero_factura']}",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Fecha de emisión:</b> {fecha}",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Venta asociada:</b> {factura['id_venta']}",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Estado:</b> {factura['estado']}",
                estilos['Normal']
            )
        )

        elementos.append(Spacer(1, 15))

        # DATOS DEL CLIENTE
        elementos.append(
            Paragraph(
                "<b>DATOS DEL CLIENTE</b>",
                estilos['Heading2']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Nombre:</b> {factura['cliente_nombre'] or 'No registrado'}",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Documento:</b> {factura['documento_cliente'] or 'No registrado'}",
                estilos['Normal']
            )
        )

        elementos.append(
            Paragraph(
                f"<b>Teléfono:</b> {factura['telefono_cliente'] or 'No registrado'}",
                estilos['Normal']
            )
        )

        elementos.append(Spacer(1, 20))

        # TABLA DE PRODUCTOS
        datos_tabla = [
            [
                'Producto',
                'Cantidad',
                'Precio unitario',
                'Subtotal'
            ]
        ]

        for producto in productos:
            datos_tabla.append([
                producto['nombre'],
                str(producto['cantidad']),
                f"${float(producto['precio_unitario']):,.0f}",
                f"${float(producto['subtotal']):,.0f}"
            ])

        tabla = Table(
            datos_tabla,
            colWidths=[
                2.5 * inch,
                0.8 * inch,
                1.2 * inch,
                1.2 * inch
            ]
        )

        tabla.setStyle(TableStyle([
            (
                'BACKGROUND',
                (0, 0),
                (-1, 0),
                colors.HexColor('#A8C686')
            ),
            (
                'TEXTCOLOR',
                (0, 0),
                (-1, 0),
                colors.HexColor('#3A2F2F')
            ),
            (
                'FONTNAME',
                (0, 0),
                (-1, 0),
                'Helvetica-Bold'
            ),
            (
                'GRID',
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                'ALIGN',
                (1, 1),
                (-1, -1),
                'CENTER'
            ),
            (
                'PADDING',
                (0, 0),
                (-1, -1),
                8
            ),
        ]))

        elementos.append(tabla)
        elementos.append(Spacer(1, 20))

        # TOTAL DE LA FACTURA
        total = f"${float(factura['total']):,.0f}"

        elementos.append(
            Paragraph(
                f"<b>TOTAL DE LA COMPRA: {total}</b>",
                estilos['Heading2']
            )
        )

        elementos.append(Spacer(1, 30))

        # MENSAJE FINAL
        despedida = estilos['Normal']
        despedida.alignment = TA_CENTER

        elementos.append(
            Paragraph(
                "¡Gracias por tu compra!",
                despedida
            )
        )

        # GENERAR Y DESCARGAR PDF
        documento.build(elementos)

        archivo.seek(0)

        return send_file(
            archivo,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f"{factura['numero_factura']}.pdf"
        )

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        cursor.close()
        conexion.close()
