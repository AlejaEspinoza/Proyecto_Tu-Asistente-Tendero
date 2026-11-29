
import { NavLink } from 'react-router-dom';

function Sidebar() {
  return (
    <aside className="sidebar">
      <h2>Tu Asistente</h2>
      <p className="sidebar-subtitle">Tendero</p>

      <nav>
        <NavLink to="/">Inicio</NavLink>
        <NavLink to="/ventas">Ventas</NavLink>
        <NavLink to="/inventario">Inventario</NavLink>
        <NavLink to="/proveedores">Proveedores</NavLink>
        <NavLink to="/facturacion">Facturación</NavLink>
      </nav>

      <div className="sidebar-footer">
        Administración de tu negocio
      </div>
    </aside>
  );
}

export default Sidebar;
