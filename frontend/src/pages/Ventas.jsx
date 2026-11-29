
import { useState, useEffect, useContext } from 'react';
import api from '../services/api';
import { AppContext } from '../context/AppContext';

function Ventas() {
  const [productos, setProductos] = useState([]);
  const { estado, dispatch } = useContext(AppContext);
  const [productoSeleccionado, setProductoSeleccionado] = useState('');
  const [cantidad, setCantidad] = useState(1);
  const detalles = estado.carrito;

  // DATOS DEL CLIENTE
  const [clienteNombre, setClienteNombre] = useState('');
  const [documentoCliente, setDocumentoCliente] = useState('');
  const [telefonoCliente, setTelefonoCliente] = useState('');

  useEffect(() => {
    cargarProductos();
  }, []);

  const cargarProductos = async () => {
    try {
      const respuesta = await api.get('/api/productos');
      setProductos(respuesta.data);
    } catch (error) {
      console.error('Error al cargar productos:', error);
      alert('No fue posible cargar los productos.');
    }
  };

  // REGISTRAR UNA VENTA
  const registrarVenta = async () => {
    if (detalles.length === 0) {
      alert('Agrega al menos un producto a la venta.');
      return;
    }

    const datosVenta = {
      cliente_nombre: clienteNombre.trim(),
      documento_cliente: documentoCliente.trim(),
      telefono_cliente: telefonoCliente.trim(),
      productos: detalles.map((detalle) => ({
        id_producto: detalle.id_producto,
        cantidad: detalle.cantidad
      }))
    };

    try {
      const respuesta = await api.post('/api/ventas', datosVenta);

      alert(
        `¡Venta registrada correctamente!\nNúmero de venta: ${respuesta.data.id_venta}\nCliente: ${respuesta.data.cliente_nombre || 'No registrado'}\nTotal: $${Number(respuesta.data.total).toLocaleString('es-CO')}`
      );

      dispatch({ type: 'LIMPIAR_CARRITO' });
      setClienteNombre('');
      setDocumentoCliente('');
      setTelefonoCliente('');

      await cargarProductos();

    } catch (error) {
      console.error('Error al registrar la venta:', error);

      const mensaje = error.response?.data?.error ||
        'No fue posible registrar la venta.';

      alert(mensaje);
      await cargarProductos();
    }
  };

 // AGREGAR PRODUCTOS A LA VENTA
const agregarProducto = () => {
  const producto = productos.find(
    (p) => p.id_producto === Number(productoSeleccionado)
  );

  if (!producto) {
    alert('Selecciona un producto.');
    return;
  }

  if (Number(cantidad) < 1) {
    alert('La cantidad debe ser mayor que cero.');
    return;
  }

  if (Number(cantidad) > producto.cantidad) {
    alert('No hay suficiente inventario disponible.');
    return;
  }

  const existente = detalles.find(
    (d) => d.id_producto === producto.id_producto
  );

  if (existente) {
    alert('Este producto ya está agregado a la venta.');
    return;
  }

  dispatch({
    type: 'AGREGAR_PRODUCTO',
    payload: {
      id_producto: producto.id_producto,
      nombre: producto.nombre,
      precio: Number(producto.precio),
      cantidad: Number(cantidad),
      subtotal: Number(producto.precio) * Number(cantidad)
    }
  });

  setProductoSeleccionado('');
  setCantidad(1);
};
  // CALCULAR TOTAL
  const total = detalles.reduce(
    (suma, detalle) => suma + detalle.subtotal,
    0
  );

  return (
    <section className="module-section">
      <h2>Ventas</h2>
      <p>Registra y administra las ventas de tu tienda.</p>

      <div className="module-card">
        <h3>Datos del cliente</h3>

        <form onSubmit={(e) => e.preventDefault()}>
          <input
            type="text"
            placeholder="Nombre completo del cliente"
            value={clienteNombre}
            onChange={(e) => setClienteNombre(e.target.value)}
          />

          <input
            type="text"
            placeholder="Documento de identidad"
            value={documentoCliente}
            onChange={(e) => setDocumentoCliente(e.target.value)}
          />

          <input
            type="tel"
            placeholder="Teléfono del cliente"
            value={telefonoCliente}
            onChange={(e) => setTelefonoCliente(e.target.value)}
          />
        </form>
      </div>

      <div className="module-card" style={{ marginTop: '25px' }}>
        <h3>Agregar productos</h3>

        <form onSubmit={(e) => e.preventDefault()}>
          <select
            value={productoSeleccionado}
            onChange={(e) => setProductoSeleccionado(e.target.value)}
          >
            <option value="">Seleccionar producto</option>

            {productos.map((producto) => (
              <option
                key={producto.id_producto}
                value={producto.id_producto}
              >
                {producto.nombre} - $
                {Number(producto.precio).toLocaleString('es-CO')}
                {' '} (Stock: {producto.cantidad})
              </option>
            ))}
          </select>

          <input
            type="number"
            min="1"
            placeholder="Cantidad"
            value={cantidad}
            onChange={(e) => setCantidad(e.target.value)}
          />

          <button type="button" onClick={agregarProducto}>
            Agregar producto
          </button>
        </form>
      </div>

      <div className="module-card" style={{ marginTop: '25px' }}>
        <h3>Detalle de la venta</h3>

        <table>
          <thead>
            <tr>
              <th>Producto</th>
              <th>Precio</th>
              <th>Cantidad</th>
              <th>Subtotal</th>
              <th>Acciones</th>
            </tr>
          </thead>

          <tbody>
            {detalles.map((detalle) => (
              <tr key={detalle.id_producto}>
                <td>{detalle.nombre}</td>
                <td>${detalle.precio.toLocaleString('es-CO')}</td>
                <td>{detalle.cantidad}</td>
                <td>${detalle.subtotal.toLocaleString('es-CO')}</td>
                <td>
                  <button
                    type="button"
                    onClick={() =>
                      dispatch({
                      type: 'QUITAR_PRODUCTO',
                      payload: detalle.id_producto
                      })
                    }
                    style={{ backgroundColor: '#C94C4C' }}
                  >
                    Quitar
                  </button>
                </td>
              </tr>
            ))}

            {detalles.length === 0 && (
              <tr>
                <td colSpan="5">Aún no hay productos agregados.</td>
              </tr>
            )}
          </tbody>
        </table>

        <h3 style={{ marginTop: '20px' }}>
          Total de la venta: ${total.toLocaleString('es-CO')}
        </h3>

        <button
          type="button"
          onClick={registrarVenta}
          disabled={detalles.length === 0}
          style={{ marginTop: '20px' }}
        >
          Confirmar venta
        </button>
      </div>
    </section>
  );
}

export default Ventas;

