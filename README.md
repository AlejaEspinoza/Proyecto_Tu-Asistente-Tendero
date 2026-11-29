# Tu Asistente Tendero

**Aplicación web para la administración de tiendas de barrio.**

## Descripción del proyecto

Tu Asistente Tendero es una aplicación web diseñada para facilitar la administración de pequeños negocios y tiendas de barrio. El sistema permite gestionar productos, controlar el inventario, registrar ventas, administrar proveedores y generar facturas.

La aplicación cuenta con una interfaz desarrollada con ReactJS y un backend creado con Python Flask, conectado a una base de datos MySQL. Su objetivo es ofrecer una herramienta práctica y organizada que facilite las actividades diarias de los tenderos.

## Funcionalidades principales

- **Panel principal:** muestra estadísticas generales del negocio, como ventas del día, productos registrados, productos por agotarse y facturas generadas.
- **Ventas:** permite registrar ventas, ingresar los datos del cliente, agregar productos y calcular el total de la compra.
- **Inventario:** permite consultar, registrar, actualizar y eliminar productos, además de identificar aquellos con pocas unidades disponibles.
- **Proveedores:** permite registrar, consultar, actualizar y eliminar información de los proveedores.
- **Facturación:** permite generar facturas y descargar los documentos en formato PDF.

## Tecnologías utilizadas

### Frontend
- ReactJS
- JavaScript
- HTML5
- CSS3
- Vite
- React Router
- Axios

### Backend
- Python
- Flask
- Flask-CORS
- Flasgger (Swagger)
- MySQL Connector
- ReportLab

### Base de datos
- MySQL

### Herramientas de desarrollo
- Visual Studio Code
- MySQL Workbench
- Git
- GitHub

## Estructura del proyecto

```text
Proyecto_Tu_Asistente_Tendero/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   ├── productos.py
│   │   │   ├── proveedores.py
│   │   │   ├── ventas.py
│   │   │   └── facturas.py
│   │   ├── __init__.py
│   │   └── database.py
│   ├── requirements.txt
│   └── run.py
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── database/
│   ├── tu_asistente_tendero.sql
│   └── datos_iniciales.sql
│
├── .gitignore
└── README.md
```

## Instalación y ejecución

Para ejecutar el proyecto localmente se deben seguir los siguientes pasos:

### 1. Descargar el proyecto

Clonar el repositorio desde GitHub:

```bash
git clone https://github.com/AlejaEspinoza/Proyecto_Tu-Asistente-Tendero.git
```

Ingresar a la carpeta del proyecto:

```bash
cd Proyecto_Tu-Asistente-Tendero
```

### 2. Configurar la base de datos

Para preparar la base de datos en MySQL Workbench, seguir estos pasos:

1. Abrir MySQL Workbench y conectarse al servidor local.
2. Abrir y ejecutar el archivo `database/tu_asistente_tendero.sql` para crear la estructura de la base de datos y sus tablas.
3. Abrir y ejecutar el archivo `database/datos_iniciales.sql` para cargar las categorías, los productos y los proveedores de ejemplo.
4. Verificar que se encuentren creadas las siguientes tablas: `categorias`, `productos`, `proveedores`, `ventas`, `detalle_ventas` y `facturas`.

Los archivos SQL deben ejecutarse en ese orden.

### 3. Configurar el backend

Crear un entorno virtual desde la carpeta principal:

```bash
python -m venv venv
```

Activar el entorno virtual en Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r backend/requirements.txt
```

Configurar la variable de entorno `DB_PASSWORD` con la contraseña del usuario de MySQL. Esta contraseña debe mantenerse de forma local y no debe publicarse en GitHub.

Iniciar el servidor Flask desde la carpeta principal:

```bash
python -m backend.run
```

El backend estará disponible en:

http://127.0.0.1:5000

La documentación de los servicios API se puede consultar en:

http://127.0.0.1:5000/apidocs/

### 4. Configurar el frontend

Abrir una nueva terminal y entrar a la carpeta frontend:

```bash
cd frontend
```

Instalar las dependencias:

```bash
npm install
```

Iniciar el servidor de desarrollo:

```bash
npm run dev
```

El frontend estará disponible en:

http://localhost:5173

## Documentación de la API

La aplicación utiliza servicios REST para permitir la comunicación entre el frontend y el backend.

Los principales servicios están organizados en los siguientes módulos:

- **Productos:** consulta, registro, actualización y eliminación de productos.
- **Proveedores:** consulta, registro, actualización y eliminación de proveedores.
- **Ventas:** consulta y registro de ventas.
- **Facturas:** consulta, generación y descarga de facturas en PDF.

La documentación de los servicios se encuentra disponible mediante Swagger en:

http://127.0.0.1:5000/apidocs/

## Hooks y Context API

En el frontend se utilizan Hooks de ReactJS para manejar la información y controlar los cambios de los componentes.

- `useState`: permite administrar estados dentro de los componentes.
- `useEffect`: permite ejecutar consultas y acciones cuando se carga un componente.
- `useContext`: permite acceder a información compartida entre diferentes componentes.
- `useReducer`: permite controlar las acciones relacionadas con el carrito de productos de una venta.

También se implementa Context API para compartir el estado del carrito entre los componentes de la aplicación.

## Base de datos

La base de datos se encuentra organizada en seis tablas principales:

- `categorias`
- `productos`
- `proveedores`
- `ventas`
- `detalle_ventas`
- `facturas`

Los archivos SQL incluidos en el repositorio permiten crear la estructura de la base de datos y cargar información inicial para realizar pruebas.

## Requisitos para ejecutar el proyecto

- Python instalado.
- Node.js y npm instalados.
- MySQL Server.
- MySQL Workbench.
- Visual Studio Code (recomendado).
- Git.

## Repositorio en GitHub

El código fuente de Tu Asistente Tendero se encuentra disponible en el siguiente repositorio:

https://github.com/AlejaEspinoza/Proyecto_Tu-Asistente-Tendero

## Autora

Proyecto académico desarrollado como parte del proceso de formación en Ingeniería de Software.
