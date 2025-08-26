# 🚀 Configuración Rápida - Dashboard PostgreSQL

## ⚡ Conexión a tu Base de Datos (2 minutos)

### 1. Editar Credenciales
Abre el archivo `dashboard-backend/src/database_config.py` y actualiza la línea 9-15:

```python
def __init__(self):
    self.connection_params = {
        'host': 'n8n_postgres_clientes',           # ✅ Tu host
        'port': 5432,                              # ✅ Tu puerto  
        'database': 'hostory_message',             # ✅ Tu base de datos
        'user': 'postgres',                        # ✅ Tu usuario
        'password': '2ba830ec6655a206ce20'        # ✅ Tu contraseña
    }
```

### 2. Ejecutar Dashboard
```bash
cd dashboard-backend
source venv/bin/activate
python src/main.py
```

### 3. Abrir en Navegador
Visita: `http://localhost:5000`

## 🎯 ¡Listo! Tu Dashboard Está Funcionando

### ✅ Funcionalidades Disponibles:
- 📊 **Visualización automática** de todas tus tablas
- 🔍 **Búsqueda instantánea** en cualquier campo
- ⬇️ **Exportación** a CSV y Excel
- 🌙 **Tema oscuro/claro**
- 📱 **Responsive** para móvil y escritorio
- 🔄 **Ordenamiento** por cualquier columna
- 📄 **Paginación** automática

### 🛠️ Si Tienes Problemas:

#### Error de Conexión:
```bash
# Verifica la conexión
cd dashboard-backend
source venv/bin/activate
python -c "from src.database_config import db_connection; print('Tablas encontradas:', db_connection.get_all_tables())"
```

#### Puerto Ocupado:
Cambia el puerto en `src/main.py` línea 40:
```python
app.run(host='0.0.0.0', port=5001, debug=True)  # Cambiar 5000 por 5001
```

#### Dependencias Faltantes:
```bash
cd dashboard-backend
source venv/bin/activate
pip install -r requirements.txt
```

## 🚀 Versión Demo (Sin PostgreSQL)

Si quieres probar el dashboard sin configurar PostgreSQL:

```bash
cd dashboard-demo
source venv/bin/activate
python src/main.py
```

Esta versión usa datos simulados pero tiene todas las funcionalidades.

## 📞 Soporte Inmediato

### Comandos de Diagnóstico:
```bash
# 1. Verificar Python
python --version

# 2. Verificar dependencias
cd dashboard-backend && source venv/bin/activate && pip list

# 3. Test de conexión DB
python -c "import psycopg2; print('psycopg2 OK')"

# 4. Test completo
python src/main.py
```

### Logs en Tiempo Real:
El servidor muestra logs detallados en la consola. Cualquier error aparecerá ahí.

---

**💡 Tip**: Mantén la consola abierta para ver los logs mientras usas el dashboard.

