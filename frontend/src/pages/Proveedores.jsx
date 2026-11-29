import { useState, useEffect } from 'react';
import api from '../services/api';

function Proveedores() {
  const [proveedores, setProveedores] = useState([]);

  const [nombre, setNombre] = useState('');
  const [telefono, setTelefono] = useState('');
  const [correo, setCorreo] = useState('');
  const [direccion, setDireccion] = useState('');
  const [proveedorEditando, setProveedorEditando] = useState(null);

  const cargarProveedores = async () => {
    try {
      const respuesta = await api.get('/api/proveedores');
      setProveedores(respuesta.data);
    } catch (error) {
      console.error('Error al cargar proveedores:', error);
      alert('No fue posible cargar los proveedores.');
    }
  };

  useEffect(() => {
    cargarProveedores();
  }, []);

  const editarProveedor = (proveedor) => {
  setProveedorEditando(proveedor.id_proveedor);
  setNombre(proveedor.nombre);
  setTelefono(proveedor.telefono || '');
  setCorreo(proveedor.correo || '');
  setDireccion(proveedor.direccion || '');

  window.scrollTo({ top: 0, behavior: 'smooth' });
};

const eliminarProveedor = async (id) => {
  const confirmar = window.confirm(
    '¿Estás segura de que deseas eliminar este proveedor?'
  );

  if (!confirmar) return;

  try {
    await api.delete(`/api/proveedores/${id}`);

    alert('¡Proveedor eliminado correctamente!');

    await cargarProveedores();

    if (proveedorEditando === id) {
      setNombre('');
      setTelefono('');
      setCorreo('');
      setDireccion('');
      setProveedorEditando(null);
    }

  } catch (error) {
    console.error('Error al eliminar proveedor:', error);
    alert('No fue posible eliminar el proveedor.');
  }
};
const registrarProveedor = async (e) => {
  e.preventDefault();

  if (!nombre.trim()) {
    alert('Por favor, ingresa el nombre del proveedor.');
    return;
  }

  const datosProveedor = {
    nombre: nombre.trim(),
    telefono,
    correo,
    direccion
  };

  try {
    if (proveedorEditando !== null) {
      await api.put(
        `/api/proveedores/${proveedorEditando}`,
        datosProveedor
      );

      alert('¡Proveedor actualizado correctamente!');
    } else {
      await api.post('/api/proveedores', datosProveedor);

      alert('¡Proveedor registrado correctamente!');
    }

    setNombre('');
    setTelefono('');
    setCorreo('');
    setDireccion('');
    setProveedorEditando(null);

    await cargarProveedores();

  } catch (error) {
    console.error('Error al guardar proveedor:', error);
    alert('No fue posible guardar el proveedor.');
  }
};

  return (
    <section className="module-section">
      <h2>Proveedores</h2>
      <p>Organiza la información de las personas y empresas que abastecen tu tienda.</p>

      <div className="module-card">
        <h3>Registrar proveedor</h3>

        <form onSubmit={registrarProveedor}>
          <input
            type="text"
            placeholder="Nombre del proveedor"
            value={nombre}
            onChange={(e) => setNombre(e.target.value)}
          />

          <input
            type="text"
            placeholder="Teléfono"
            value={telefono}
            onChange={(e) => setTelefono(e.target.value)}
          />

          <input
            type="email"
            placeholder="Correo electrónico"
            value={correo}
            onChange={(e) => setCorreo(e.target.value)}
          />

          <input
            type="text"
            placeholder="Dirección"
            value={direccion}
            onChange={(e) => setDireccion(e.target.value)}
          />

          <button type="submit">
  {proveedorEditando !== null
    ? 'Actualizar proveedor'
    : 'Registrar proveedor'}
</button>
        </form>
      </div>

      <div className="module-card" style={{ marginTop: '25px' }}>
        <h3>Listado de proveedores</h3>

        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Teléfono</th>
              <th>Correo</th>
              <th>Dirección</th>
              <th>Acciones</th>
            </tr>
          </thead>

          <tbody>
            {proveedores.map((proveedor) => (
              <tr key={proveedor.id_proveedor}>
                <td>{proveedor.nombre}</td>
                <td>{proveedor.telefono}</td>
                <td>{proveedor.correo}</td>
                <td>{proveedor.direccion}</td>
                
<td>
  <button
    type="button"
    onClick={() => editarProveedor(proveedor)}
  >
    Editar
  </button>

  <button
    type="button"
    onClick={() => eliminarProveedor(proveedor.id_proveedor)}
    style={{
      marginLeft: '8px',
      backgroundColor: '#C94C4C'
    }}
  >
    Eliminar
  </button>
</td>
              </tr>
            ))}

            {proveedores.length === 0 && (
              <tr>
                <td colSpan="4">Aún no hay proveedores registrados.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}

export default Proveedores;
