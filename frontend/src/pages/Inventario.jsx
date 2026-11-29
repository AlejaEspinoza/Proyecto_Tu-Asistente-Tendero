
import { useState, useEffect } from 'react';
import api from '../services/api';

function Inventario() {
  const [productos, setProductos] = useState([]);
  const [categorias, setCategorias] = useState([]);

  const [nombre, setNombre] = useState('');
  const [categoria, setCategoria] = useState('');
  const [precio, setPrecio] = useState('');
  const [cantidad, setCantidad] = useState('');
  const [productoEditando, setProductoEditando] = useState(null);

  // CARGAR PRODUCTOS Y CATEGORÍAS
  const cargarProductos = async () => {
    try {
      const respuesta = await api.get('/api/productos');
      setProductos(respuesta.data);
    } catch (error) {
      console.error('Error al cargar los productos:', error);
      alert('No fue posible cargar los productos.');
    }
  };

  useEffect(() => {
    cargarProductos();

    const cargarCategorias = async () => {
      try {
        const respuesta = await api.get('/api/categorias');
        setCategorias(respuesta.data);
      } catch (error) {
        console.error('Error al cargar las categorías:', error);
        alert('No fue posible cargar las categorías.');
      }
    };

    cargarCategorias();
  }, []);

  // PRODUCTOS CON EXISTENCIAS BAJAS
  const productosBajos = productos.filter(
    (producto) => producto.cantidad <= 5
  );

  // LIMPIAR FORMULARIO
  const limpiarFormulario = () => {
    setNombre('');
    setCategoria('');
    setPrecio('');
    setCantidad('');
    setProductoEditando(null);
  };

  // REGISTRAR O ACTUALIZAR PRODUCTO
  const registrarProducto = async (e) => {
    e.preventDefault();

    if (
      !nombre.trim() ||
      !categoria ||
      precio === '' ||
      cantidad === ''
    ) {
      alert('Por favor, completa todos los campos.');
      return;
    }

    const datosProducto = {
      nombre: nombre.trim(),
      id_categoria: Number(categoria),
      precio: Number(precio),
      cantidad: Number(cantidad)
    };

    try {
      if (productoEditando !== null) {
        await api.put(
          `/api/productos/${productoEditando}`,
          datosProducto
        );

        alert('¡Producto actualizado correctamente!');
      } else {
        await api.post('/api/productos', datosProducto);

        alert('¡Producto registrado correctamente!');
      }

      await cargarProductos();
      limpiarFormulario();

    } catch (error) {
      console.error('Error al guardar el producto:', error);
      alert('No fue posible guardar el producto.');
    }
  };

  // CARGAR DATOS PARA EDITAR
  const editarProducto = (producto) => {
    setProductoEditando(producto.id_producto);
    setNombre(producto.nombre);
    setCategoria(String(producto.id_categoria));
    setPrecio(String(producto.precio));
    setCantidad(String(producto.cantidad));

    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  };

  // ELIMINAR PRODUCTO
  const eliminarProducto = async (id) => {
    const confirmar = window.confirm(
      '¿Estás segura de que deseas eliminar este producto?'
    );

    if (!confirmar) return;

    try {
      await api.delete(`/api/productos/${id}`);

      alert('¡Producto eliminado correctamente!');

      await cargarProductos();

      if (productoEditando === id) {
        limpiarFormulario();
      }

    } catch (error) {
      console.error('Error al eliminar el producto:', error);
      alert(
        'No fue posible eliminar el producto. Puede estar relacionado con una venta.'
      );
    }
  };

  return (
    <section className="module-section">
      <h2>Inventario</h2>
      <p>Consulta y administra los productos de tu tienda.</p>

      <div className="module-card">
        <h3>
          {productoEditando !== null
            ? 'Editar producto'
            : 'Registrar producto'}
        </h3>

        <form onSubmit={registrarProducto}>
          <input
            type="text"
            placeholder="Nombre del producto"
            value={nombre}
            onChange={(e) => setNombre(e.target.value)}
          />

          <select
            value={categoria}
            onChange={(e) => setCategoria(e.target.value)}
          >
            <option value="">Selecciona una categoría</option>

            {categorias.map((item) => (
              <option
                key={item.id_categoria}
                value={item.id_categoria}
              >
                {item.nombre}
              </option>
            ))}
          </select>

          <input
            type="number"
            placeholder="Precio"
            min="0"
            value={precio}
            onChange={(e) => setPrecio(e.target.value)}
          />

          <input
            type="number"
            placeholder="Cantidad disponible"
            min="0"
            value={cantidad}
            onChange={(e) => setCantidad(e.target.value)}
          />

          <button type="submit">
            {productoEditando !== null
              ? 'Guardar cambios'
              : 'Registrar producto'}
          </button>

          {productoEditando !== null && (
            <button type="button" onClick={limpiarFormulario}>
              Cancelar edición
            </button>
          )}
        </form>
      </div>

      {productosBajos.length > 0 && (
        <div className="module-card stock-alert">
          <h3>⚠️ Productos con existencias bajas</h3>

          {productosBajos.map((producto) => (
            <p key={producto.id_producto}>
              {producto.nombre}: quedan {producto.cantidad} unidades.
            </p>
          ))}
        </div>
      )}

      <div className="module-card">
        <h3>Productos registrados ({productos.length})</h3>

        {productos.length === 0 ? (
          <p>Aún no hay productos registrados.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Producto</th>
                <th>Categoría</th>
                <th>Precio</th>
                <th>Cantidad</th>
                <th>Acciones</th>
              </tr>
            </thead>

            <tbody>
              {productos.map((producto) => (
                <tr key={producto.id_producto}>
                  <td>{producto.nombre}</td>
                  <td>{producto.categoria}</td>
                  <td>
                    ${Number(producto.precio).toLocaleString('es-CO')}
                  </td>
                  <td>{producto.cantidad}</td>
                  <td>
                    <button
                      type="button"
                      onClick={() => editarProducto(producto)}
                    >
                      Editar
                    </button>

                    <button
                      type="button"
                      onClick={() => eliminarProducto(producto.id_producto)}
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </section>
  );
}

export default Inventario;



