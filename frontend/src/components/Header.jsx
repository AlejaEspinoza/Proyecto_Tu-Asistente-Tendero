
import { useContext } from 'react';
import { AppContext } from '../context/AppContext';

function Header() {
  const { estado } = useContext(AppContext);
  const cantidadProductos = estado.carrito.reduce(
  (total, producto) => total + Number(producto.cantidad),
  0
);

  return (
    <header className="top-header">
      <div>
        <h1>Panel principal</h1>
        <p>Bienvenido a Tu Asistente Tendero</p>
      </div>

      <div className="user-profile">
        <span>Administrador</span>
        <span>🛒 Carrito: {cantidadProductos} unidades</span>
      </div>
    </header>
  );
}

export default Header;