# Dashboard PostgreSQL - Gestión de Datos

Un dashboard web interactivo y moderno para visualizar y gestionar datos de PostgreSQL con detección automática de tablas y funcionalidades avanzadas.

## 🚀 Características Principales

### ✨ Funcionalidades Implementadas

- **Conexión Automática a PostgreSQL**: Detecta automáticamente todas las tablas de la base de datos
- **Menú Dinámico**: Submenú desplegable que se actualiza automáticamente con las tablas disponibles
- **Grid Interactivo**: Tabla dinámica que se adapta a cualquier estructura de datos
- **Búsqueda Avanzada**: Filtrado en tiempo real por cualquier campo
- **Ordenamiento**: Ordenamiento ascendente/descendente por cualquier columna
- **Paginación**: Navegación eficiente para grandes volúmenes de datos
- **Exportación**: Descarga de datos en formato CSV y Excel
- **Tema Claro/Oscuro**: Interfaz adaptable con soporte para ambos temas
- **Diseño Responsive**: Compatible con escritorio y dispositivos móviles
- **Interfaz Moderna**: Diseño profesional usando Tailwind CSS y shadcn/ui

### 🎨 Diseño y UX

- Interfaz limpia y profesional estilo dashboards modernos (Airtable, Retool, Notion)
- Transiciones suaves y micro-interacciones
- Iconografía consistente con Lucide Icons
- Paleta de colores moderna y accesible
- Tipografía optimizada para legibilidad

## 📁 Estructura del Proyecto

```
dashboard-postgresql/
├── dashboard-backend/          # Backend Flask
│   ├── src/
│   │   ├── routes/
│   │   │   ├── dashboard.py    # API endpoints principales
│   │   │   └── dashboard_mock.py # API con datos simulados
│   │   ├── static/             # Frontend construido
│   │   ├── database_config.py  # Configuración PostgreSQL
│   │   ├── mock_database.py    # Base de datos simulada
│   │   ├── main.py            # Servidor principal
│   │   └── main_demo.py       # Servidor demo
│   ├── venv/                  # Entorno virtual Python
│   └── requirements.txt       # Dependencias Python
├── dashboard-frontend/         # Frontend React
│   ├── src/
│   │   ├── components/ui/     # Componentes shadcn/ui
│   │   ├── App.jsx           # Componente principal
│   │   └── App.css           # Estilos globales
│   ├── dist/                 # Build de producción
│   └── package.json          # Dependencias Node.js
└── dashboard-demo/            # Versión demo para despliegue
    └── src/                   # Código optimizado para demo
```

## 🛠️ Tecnologías Utilizadas

### Backend
- **Flask**: Framework web Python
- **PostgreSQL**: Base de datos principal
- **psycopg2**: Conector PostgreSQL
- **pandas**: Manipulación de datos
- **openpyxl**: Exportación Excel
- **Flask-CORS**: Soporte CORS

### Frontend
- **React**: Framework JavaScript
- **Vite**: Build tool y dev server
- **Tailwind CSS**: Framework CSS
- **shadcn/ui**: Componentes UI
- **Lucide Icons**: Iconografía
- **Framer Motion**: Animaciones

## 📋 API Endpoints

### Gestión de Tablas
- `GET /api/dashboard/tables` - Lista todas las tablas disponibles
- `GET /api/dashboard/tables/{table}/columns` - Obtiene columnas de una tabla
- `GET /api/dashboard/tables/{table}/data` - Obtiene datos con paginación, filtros y ordenamiento

### Exportación
- `GET /api/dashboard/tables/{table}/export/csv` - Exporta tabla a CSV
- `GET /api/dashboard/tables/{table}/export/excel` - Exporta tabla a Excel

### Sistema
- `GET /api/dashboard/health` - Verifica estado del sistema

### Parámetros de Query Soportados
- `page`: Número de página (default: 1)
- `per_page`: Registros por página (default: 50, max: 1000)
- `search`: Término de búsqueda
- `sort_column`: Columna para ordenar
- `sort_direction`: Dirección del ordenamiento (asc/desc)

## 🚀 Instalación y Configuración

### Prerrequisitos
- Python 3.11+
- Node.js 20+
- PostgreSQL 14+
- pnpm (recomendado) o npm

### Configuración del Backend

1. **Crear entorno virtual**:
```bash
cd dashboard-backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\\Scripts\\activate  # Windows
```

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Configurar base de datos**:
Editar `src/database_config.py` con tus credenciales:
```python
self.connection_params = {
    'host': 'tu_host',
    'port': 5432,
    'database': 'tu_base_de_datos',
    'user': 'tu_usuario',
    'password': 'tu_contraseña'
}
```

4. **Ejecutar servidor**:
```bash
python src/main.py
```

### Configuración del Frontend

1. **Instalar dependencias**:
```bash
cd dashboard-frontend
pnpm install
```

2. **Desarrollo**:
```bash
pnpm run dev
```

3. **Producción**:
```bash
pnpm run build
```

### Despliegue Integrado

Para desplegar como aplicación completa:

1. **Construir frontend**:
```bash
cd dashboard-frontend
pnpm run build
```

2. **Copiar al backend**:
```bash
cp -r dist/* ../dashboard-backend/src/static/
```

3. **Ejecutar servidor integrado**:
```bash
cd dashboard-backend
source venv/bin/activate
python src/main.py
```

La aplicación estará disponible en `http://localhost:5000`

## 🔧 Configuración para tu Base de Datos

### Paso 1: Actualizar Credenciales
Modifica el archivo `dashboard-backend/src/database_config.py`:

```python
def __init__(self):
    self.connection_params = {
        'host': 'n8n_postgres_clientes',        # Tu host
        'port': 5432,                           # Tu puerto
        'database': 'hostory_message',          # Tu base de datos
        'user': 'postgres',                     # Tu usuario
        'password': '2ba830ec6655a206ce20'     # Tu contraseña
    }
```

### Paso 2: Verificar Conectividad
Ejecuta el test de conexión:
```bash
cd dashboard-backend
source venv/bin/activate
python -c "from src.database_config import db_connection; print('Tablas:', db_connection.get_all_tables())"
```

### Paso 3: Ejecutar Dashboard
```bash
python src/main.py
```

## 📱 Uso del Dashboard

### Navegación Principal
1. **Selección de Tabla**: Usa el menú desplegable en la barra lateral
2. **Búsqueda**: Escribe en el campo de búsqueda para filtrar datos
3. **Ordenamiento**: Haz clic en los encabezados de columna
4. **Paginación**: Usa los controles en la parte inferior
5. **Exportación**: Botones CSV/Excel en la barra superior
6. **Tema**: Botón sol/luna en la esquina superior derecha

### Funcionalidades Avanzadas
- **Búsqueda Global**: Busca en todas las columnas simultáneamente
- **Ordenamiento Múltiple**: Indica dirección con flechas
- **Exportación Completa**: Descarga todos los datos, no solo la página actual
- **Responsive**: Funciona perfectamente en móviles y tablets

## 🎯 Casos de Uso

### Administración de Datos
- Visualización rápida de cualquier tabla
- Búsqueda y filtrado de registros específicos
- Exportación para análisis externos
- Monitoreo de datos en tiempo real

### Análisis y Reportes
- Exploración de datos sin SQL
- Exportación para herramientas de BI
- Validación de integridad de datos
- Auditoría de registros

### Gestión Operativa
- Dashboard para equipos no técnicos
- Acceso controlado a datos sensibles
- Interfaz unificada para múltiples tablas
- Herramienta de soporte al cliente

## 🔒 Seguridad y Consideraciones

### Seguridad Implementada
- Validación de parámetros de entrada
- Protección contra inyección SQL (usando parámetros)
- CORS configurado apropiadamente
- Sanitización de nombres de tabla

### Recomendaciones Adicionales
- Implementar autenticación de usuarios
- Configurar HTTPS en producción
- Limitar acceso por IP si es necesario
- Monitorear logs de acceso
- Implementar rate limiting

## 🚀 Extensiones Futuras

### Funcionalidades Avanzadas
- **Edición en Línea**: Modificar registros directamente
- **Filtros Avanzados**: Filtros por tipo de dato y rangos
- **Gráficos**: Visualizaciones automáticas de datos
- **Alertas**: Notificaciones por cambios en datos
- **Historial**: Tracking de cambios y versiones

### Integraciones
- **Autenticación SSO**: LDAP, OAuth, SAML
- **APIs Externas**: Sincronización con otros sistemas
- **Webhooks**: Notificaciones automáticas
- **Backup Automático**: Respaldos programados

## 📞 Soporte y Mantenimiento

### Logs y Debugging
Los logs del servidor se muestran en la consola. Para debugging:
```bash
# Activar modo debug
export FLASK_DEBUG=1
python src/main.py
```

### Problemas Comunes
1. **Error de Conexión DB**: Verificar credenciales y conectividad
2. **Puerto Ocupado**: Cambiar puerto en main.py
3. **Dependencias**: Reinstalar con `pip install -r requirements.txt`
4. **CORS**: Verificar configuración en main.py

### Actualizaciones
Para actualizar el dashboard:
1. Hacer backup de la configuración actual
2. Descargar nueva versión
3. Migrar configuración personalizada
4. Probar en entorno de desarrollo
5. Desplegar en producción

## 📄 Licencia

Este proyecto está desarrollado como solución personalizada. Todos los derechos reservados.

---

**Desarrollado con ❤️ usando tecnologías modernas para una experiencia de usuario excepcional.**

