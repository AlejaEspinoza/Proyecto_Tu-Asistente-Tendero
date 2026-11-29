
import { useState, useEffect } from 'react';
import api from '../services/api';

function Facturacion() {
  const [ventas, setVentas] = useState([]);
  const [facturas, setFacturas] = useState([]);
  const [ventaSeleccionada, setVentaSeleccionada] = useState('');

  const cargarDatos = async () => {
    try {
      const respuestaVentas = await api.get('/api/ventas');
      const respuestaFacturas = await api.get('/api/facturas');

      setVentas(respuestaVentas.data);
      setFacturas(respuestaFacturas.data);
    } catch (error) {
      console.error('Error al cargar información:', error);
      alert('No fue posible cargar las ventas y facturas.');
    }
  };

  useEffect(() => {
    cargarDatos();
  }, []);

  const generarFactura = async (e) => {
    e.preventDefault();

    if (!ventaSeleccionada) {
      alert('Selecciona una venta.');
      return;
    }

    try {
      const respuesta = await api.post('/api/facturas', {
        id_venta: Number(ventaSeleccionada)
      });

      alert(
        `¡Factura generada correctamente!\nNúmero: ${respuesta.data.numero_factura}\nTotal: $${Number(respuesta.data.total).toLocaleString('es-CO')}`
      );

      setVentaSeleccionada('');
      await cargarDatos();

    } catch (error) {
      console.error('Error al generar factura:', error);

      const mensaje = error.response?.data?.error ||
        'No fue posible generar la factura.';

      alert(mensaje);
    }
  };

  return (
    <section className="module-section">
      <h2>Facturación</h2>
      <p>Genera y consulta las facturas de las ventas realizadas en tu tienda.</p>

      <div className="module-card">
        <h3>Generar factura</h3>

        <form onSubmit={generarFactura}>
          <select
            value={ventaSeleccionada}
            onChange={(e) => setVentaSeleccionada(e.target.value)}
          >
            <option value="">Seleccionar venta</option>

            {ventas
              .filter(
                (venta) =>
                  !facturas.some(
                    (factura) => factura.id_venta === venta.id_venta
                  )
              )
              .map((venta) => (
                <option key={venta.id_venta} value={venta.id_venta}>
                  Venta #{venta.id_venta} - $
                  {Number(venta.total).toLocaleString('es-CO')}
                </option>
              ))}
          </select>

          <button type="submit">
            Generar factura
          </button>
        </form>
      </div>

      <div className="module-card" style={{ marginTop: '25px' }}>
        <h3>Historial de facturas</h3>

        <table>
          <thead>
            <tr>
              <th>Número de factura</th>
              <th>Venta</th>
              <th>Fecha de emisión</th>
              <th>Total</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>

          <tbody>
            {facturas.map((factura) => (
              <tr key={factura.id_factura}>
                <td>{factura.numero_factura}</td>
                <td>#{factura.id_venta}</td>
                <td>
                  {new Date(factura.fecha_emision).toLocaleDateString('es-CO')}
                </td>
                <td>
                  ${Number(factura.total).toLocaleString('es-CO')}
                </td>
                <td>{factura.estado}</td>
                <td>
  <button
    type="button"
    onClick={() =>
      window.open(
        `http://127.0.0.1:5000/api/facturas/${factura.id_factura}/pdf`,
        '_blank'
      )
    }
  >
    Descargar PDF
  </button>
</td>
              </tr>
            ))}

            {facturas.length === 0 && (
              <tr>
                <td colSpan="6">Aún no hay facturas generadas.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}

export default Facturacion;

