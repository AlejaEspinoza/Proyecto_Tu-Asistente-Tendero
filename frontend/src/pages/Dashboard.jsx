
import { useState, useEffect } from 'react';
import api from '../services/api';

function Dashboard() {
  const [estadisticas, setEstadisticas] = useState({
    ventasHoy: 0,
    productos: 0,
    productosAgotarse: 0,
    facturas: 0
  });

  useEffect(() => {
    const cargarEstadisticas = async () => {
      try {
        const [respuestaProductos, respuestaVentas, respuestaFacturas] =
          await Promise.all([
            api.get('/api/productos'),
            api.get('/api/ventas'),
            api.get('/api/facturas')
          ]);

        const productos = respuestaProductos.data;
        const ventas = respuestaVentas.data;
        const facturas = respuestaFacturas.data;

        const hoy = new Date().toLocaleDateString('en-CA');

        const ventasHoy = ventas
          .filter(venta => {
            const fechaVenta = new Date(venta.fecha_venta)
              .toLocaleDateString('en-CA');

            return fechaVenta === hoy;
          })
          .reduce((total, venta) => total + Number(venta.total), 0);

        setEstadisticas({
          ventasHoy,
          productos: productos.length,
          productosAgotarse: productos.filter(
            producto => Number(producto.cantidad) <= 5
          ).length,
          facturas: facturas.length
        });

      } catch (error) {
        console.error('Error al cargar las estadísticas:', error);
      }
    };

    cargarEstadisticas();
  }, []);

  return (
    <div className="dashboard">

      <section className="welcome-section">
        <h2>¡Hola, tendero!</h2>
        <p>
          Administra tu negocio de manera fácil y organizada.
        </p>
      </section>

      <section className="dashboard-cards">

        <article className="dashboard-card">
          <h3>Ventas del día</h3>
          <p>${estadisticas.ventasHoy.toLocaleString('es-CO')}</p>
        </article>

        <article className="dashboard-card">
          <h3>Productos registrados</h3>
          <p>{estadisticas.productos}</p>
        </article>

        <article className="dashboard-card">
          <h3>Productos por agotarse</h3>
          <p>{estadisticas.productosAgotarse}</p>
        </article>

        <article className="dashboard-card">
          <h3>Facturas generadas</h3>
          <p>{estadisticas.facturas}</p>
        </article>

      </section>

      <section className="recent-section">
        <h2>Actividad reciente</h2>
        <p>Aquí aparecerán los movimientos de tu negocio.</p>
      </section>

    </div>
  );
}

export default Dashboard;
