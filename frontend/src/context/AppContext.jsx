
import { createContext, useReducer } from 'react';

// Crear el contexto global
export const AppContext = createContext();

// Estado inicial de la aplicación
const estadoInicial = {
  carrito: []
};

// Reducer para administrar las acciones del carrito
function appReducer(estado, accion) {
  switch (accion.type) {

    case 'AGREGAR_PRODUCTO':
      return {
        ...estado,
        carrito: [...estado.carrito, accion.payload]
      };

    case 'QUITAR_PRODUCTO':
      return {
        ...estado,
        carrito: estado.carrito.filter(
          producto => producto.id_producto !== accion.payload
        )
      };

    case 'LIMPIAR_CARRITO':
      return {
        ...estado,
        carrito: []
      };

    default:
      return estado;
  }
}

// Proveedor del contexto global
export function AppProvider({ children }) {
  const [estado, dispatch] = useReducer(
    appReducer,
    estadoInicial
  );

  return (
    <AppContext.Provider value={{ estado, dispatch }}>
      {children}
    </AppContext.Provider>
  );
}
