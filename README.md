# Tu Asistente Tendero

## Descripción del proyecto

Tu Asistente Tendero es una aplicación web diseñada para facilitar la administración de las tiendas de barrio. Permite gestionar desde un mismo sistema la información de los productos, las ventas, los proveedores y la facturación.

La aplicación busca facilitar las actividades diarias del tendero, mantener la información organizada y mejorar el control del negocio.

## Objetivo

Desarrollar una aplicación web que permita administrar de manera sencilla los procesos principales de una tienda de barrio, como el control del inventario, el registro de ventas, la gestión de proveedores y la generación de facturas.

## Funcionalidades principales

- **Panel principal:** muestra estadísticas generales del negocio, como ventas del día, productos registrados, productos por agotarse y facturas generadas.
- **Inventario:** permite consultar, agregar, editar y eliminar productos, además de revisar las cantidades disponibles.
- **Ventas:** permite seleccionar productos, gestionar el carrito, registrar ventas y almacenar la información del cliente.
- **Proveedores:** permite registrar, consultar, actualizar y eliminar información de proveedores.
- **Facturación:** permite gestionar las facturas y descargar los documentos en formato PDF.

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
- MySQL Connector
- Flasgger (Swagger)
- ReportLab

### Base de datos
- MySQL

### Herramientas de desarrollo
- Visual Studio Code
- MySQL Workbench
- Git y GitHub

## Estructura del proyecto

```text
Proyecto_Tu_Asistente_Tendero/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   ├── facturas.py
│   │   │   ├── productos.py
│   │   │   ├── proveedores.py
│   │   │   └── ventas.py
│   │   ├── database.py
│   │   └── __init__.py
│   ├── requirements.txt
│   └── run.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Requisitos para ejecutar el proyecto

- Python instalado.
- Node.js y npm instalados.
- MySQL instalado y funcionando.
- Visual Studio Code u otro editor de código.

## Instalación y ejecución

### 1. Configurar el backend

Desde la carpeta principal del proyecto, crear y activar un entorno virtual:

```bash
python -m venv venv
```

Instalar las dependencias:

```bash
pip install -r backend/requirements.txt
```

Crear un archivo `.env` en la carpeta principal del proyecto con la configuración de la contraseña de MySQL:

```env
DB_PASSWORD=tu_contraseña
```

La base de datos debe estar creada en MySQL con el nombre:

```text
tu_asistente_tendero
```

Iniciar el backend desde la carpeta principal:

```bash
python -m backend.run
```

El servidor estará disponible en:

http://127.0.0.1:5000

### 2. Configurar el frontend

Abrir una segunda terminal y entrar a la carpeta frontend:

```bash
cd frontend
```

Instalar las dependencias:

```bash
npm install
```

Iniciar la aplicación:

```bash
npm run dev
```

El frontend estará disponible en:

http://localhost:5173

### 3. Documentación de la API

La documentación de los servicios del backend se encuentra disponible mediante Swagger en:

http://127.0.0.1:5000/apidocs/

## Estado del proyecto

La aplicación cuenta con los módulos principales de inventario, ventas, proveedores, facturación y panel de estadísticas, conectados con una base de datos MySQL.

El proyecto se encuentra en desarrollo local y sus archivos fuente están disponibles en este repositorio.

## Repositorio

https://github.com/AlejaEspinoza/Proyecto_Tu-Asistente-Tendero
