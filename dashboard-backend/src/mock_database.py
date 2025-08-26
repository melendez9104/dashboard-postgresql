import json
from datetime import datetime
from typing import List, Dict, Any
import pandas as pd
from io import BytesIO

class MockDatabase:
    def __init__(self):
        # Datos simulados que replican la estructura de PostgreSQL
        self.mock_data = {
            'usuarios': [
                {'id': 1, 'nombre': 'Juan Pérez', 'email': 'juan@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 28, 'ciudad': 'Madrid'},
                {'id': 2, 'nombre': 'María García', 'email': 'maria@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 34, 'ciudad': 'Barcelona'},
                {'id': 3, 'nombre': 'Carlos López', 'email': 'carlos@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 22, 'ciudad': 'Valencia'},
                {'id': 4, 'nombre': 'Ana Martín', 'email': 'ana@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 29, 'ciudad': 'Sevilla'},
                {'id': 5, 'nombre': 'Luis Rodríguez', 'email': 'luis@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 31, 'ciudad': 'Bilbao'},
                {'id': 6, 'nombre': 'Carmen Sánchez', 'email': 'carmen@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 26, 'ciudad': 'Málaga'},
                {'id': 7, 'nombre': 'David González', 'email': 'david@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 35, 'ciudad': 'Zaragoza'},
                {'id': 8, 'nombre': 'Laura Fernández', 'email': 'laura@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 27, 'ciudad': 'Murcia'},
                {'id': 9, 'nombre': 'Miguel Torres', 'email': 'miguel@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 33, 'ciudad': 'Palma'},
                {'id': 10, 'nombre': 'Isabel Ruiz', 'email': 'isabel@email.com', 'fecha_registro': '2025-08-26T12:05:21', 'activo': True, 'edad': 30, 'ciudad': 'Las Palmas'}
            ],
            'productos': [
                {'id': 1, 'nombre': 'Laptop Dell XPS 13', 'precio': 1299.99, 'categoria': 'Electrónicos', 'stock': 15, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Laptop ultrabook con procesador Intel i7'},
                {'id': 2, 'nombre': 'iPhone 15 Pro', 'precio': 1199.99, 'categoria': 'Electrónicos', 'stock': 25, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Smartphone Apple con cámara profesional'},
                {'id': 3, 'nombre': 'Mesa de Oficina', 'precio': 299.99, 'categoria': 'Muebles', 'stock': 8, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Mesa ergonómica para oficina en casa'},
                {'id': 4, 'nombre': 'Silla Gaming', 'precio': 399.99, 'categoria': 'Muebles', 'stock': 12, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Silla gaming con soporte lumbar'},
                {'id': 5, 'nombre': 'Auriculares Sony', 'precio': 199.99, 'categoria': 'Electrónicos', 'stock': 30, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Auriculares inalámbricos con cancelación de ruido'},
                {'id': 6, 'nombre': 'Teclado Mecánico', 'precio': 149.99, 'categoria': 'Accesorios', 'stock': 20, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Teclado mecánico RGB para gaming'},
                {'id': 7, 'nombre': 'Monitor 4K', 'precio': 599.99, 'categoria': 'Electrónicos', 'stock': 10, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Monitor 27 pulgadas 4K UHD'},
                {'id': 8, 'nombre': 'Ratón Inalámbrico', 'precio': 79.99, 'categoria': 'Accesorios', 'stock': 35, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Ratón ergonómico inalámbrico'},
                {'id': 9, 'nombre': 'Webcam HD', 'precio': 89.99, 'categoria': 'Accesorios', 'stock': 18, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Cámara web Full HD para videoconferencias'},
                {'id': 10, 'nombre': 'Altavoces Bluetooth', 'precio': 129.99, 'categoria': 'Electrónicos', 'stock': 22, 'fecha_creacion': '2025-08-26T12:05:21', 'descripcion': 'Altavoces portátiles con Bluetooth 5.0'}
            ],
            'ventas': [
                {'id': 1, 'usuario_id': 1, 'producto_id': 1, 'cantidad': 1, 'precio_unitario': 1299.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 5.00},
                {'id': 2, 'usuario_id': 2, 'producto_id': 2, 'cantidad': 1, 'precio_unitario': 1199.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 0.00},
                {'id': 3, 'usuario_id': 3, 'producto_id': 5, 'cantidad': 2, 'precio_unitario': 199.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 10.00},
                {'id': 4, 'usuario_id': 4, 'producto_id': 3, 'cantidad': 1, 'precio_unitario': 299.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 0.00},
                {'id': 5, 'usuario_id': 5, 'producto_id': 6, 'cantidad': 1, 'precio_unitario': 149.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 15.00},
                {'id': 6, 'usuario_id': 1, 'producto_id': 7, 'cantidad': 1, 'precio_unitario': 599.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 0.00},
                {'id': 7, 'usuario_id': 6, 'producto_id': 8, 'cantidad': 3, 'precio_unitario': 79.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 5.00},
                {'id': 8, 'usuario_id': 7, 'producto_id': 4, 'cantidad': 1, 'precio_unitario': 399.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 20.00},
                {'id': 9, 'usuario_id': 8, 'producto_id': 9, 'cantidad': 1, 'precio_unitario': 89.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 0.00},
                {'id': 10, 'usuario_id': 9, 'producto_id': 10, 'cantidad': 2, 'precio_unitario': 129.99, 'fecha_venta': '2025-08-26T12:05:21', 'descuento': 8.00}
            ],
            'mensajes': [
                {'id': 1, 'remitente': 'admin@empresa.com', 'destinatario': 'juan@email.com', 'asunto': 'Bienvenido', 'contenido': 'Bienvenido a nuestra plataforma', 'fecha_envio': '2025-08-26T12:05:21', 'leido': True},
                {'id': 2, 'remitente': 'soporte@empresa.com', 'destinatario': 'maria@email.com', 'asunto': 'Consulta técnica', 'contenido': 'Respuesta a tu consulta sobre el producto', 'fecha_envio': '2025-08-26T12:05:21', 'leido': False},
                {'id': 3, 'remitente': 'ventas@empresa.com', 'destinatario': 'carlos@email.com', 'asunto': 'Oferta especial', 'contenido': 'Tenemos una oferta especial para ti', 'fecha_envio': '2025-08-26T12:05:21', 'leido': True},
                {'id': 4, 'remitente': 'marketing@empresa.com', 'destinatario': 'ana@email.com', 'asunto': 'Newsletter', 'contenido': 'Noticias y novedades del mes', 'fecha_envio': '2025-08-26T12:05:21', 'leido': False},
                {'id': 5, 'remitente': 'admin@empresa.com', 'destinatario': 'luis@email.com', 'asunto': 'Actualización', 'contenido': 'Actualización de términos y condiciones', 'fecha_envio': '2025-08-26T12:05:21', 'leido': True},
                {'id': 6, 'remitente': 'soporte@empresa.com', 'destinatario': 'carmen@email.com', 'asunto': 'Problema resuelto', 'contenido': 'Tu problema ha sido resuelto', 'fecha_envio': '2025-08-26T12:05:21', 'leido': False},
                {'id': 7, 'remitente': 'ventas@empresa.com', 'destinatario': 'david@email.com', 'asunto': 'Factura', 'contenido': 'Factura de tu última compra', 'fecha_envio': '2025-08-26T12:05:21', 'leido': True},
                {'id': 8, 'remitente': 'marketing@empresa.com', 'destinatario': 'laura@email.com', 'asunto': 'Encuesta', 'contenido': 'Ayúdanos con esta breve encuesta', 'fecha_envio': '2025-08-26T12:05:21', 'leido': False},
                {'id': 9, 'remitente': 'admin@empresa.com', 'destinatario': 'miguel@email.com', 'asunto': 'Mantenimiento', 'contenido': 'Mantenimiento programado del sistema', 'fecha_envio': '2025-08-26T12:05:21', 'leido': True},
                {'id': 10, 'remitente': 'soporte@empresa.com', 'destinatario': 'isabel@email.com', 'asunto': 'Nuevo ticket', 'contenido': 'Hemos recibido tu solicitud de soporte', 'fecha_envio': '2025-08-26T12:05:21', 'leido': False}
            ]
        }
        
        # Definir estructura de columnas para cada tabla
        self.table_columns = {
            'usuarios': [
                {'column_name': 'id', 'data_type': 'integer', 'is_nullable': 'NO', 'column_default': 'nextval(\'usuarios_id_seq\'::regclass)'},
                {'column_name': 'nombre', 'data_type': 'character varying', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'email', 'data_type': 'character varying', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'fecha_registro', 'data_type': 'timestamp without time zone', 'is_nullable': 'YES', 'column_default': 'CURRENT_TIMESTAMP'},
                {'column_name': 'activo', 'data_type': 'boolean', 'is_nullable': 'YES', 'column_default': 'true'},
                {'column_name': 'edad', 'data_type': 'integer', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'ciudad', 'data_type': 'character varying', 'is_nullable': 'YES', 'column_default': None}
            ],
            'productos': [
                {'column_name': 'id', 'data_type': 'integer', 'is_nullable': 'NO', 'column_default': 'nextval(\'productos_id_seq\'::regclass)'},
                {'column_name': 'nombre', 'data_type': 'character varying', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'precio', 'data_type': 'numeric', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'categoria', 'data_type': 'character varying', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'stock', 'data_type': 'integer', 'is_nullable': 'YES', 'column_default': '0'},
                {'column_name': 'fecha_creacion', 'data_type': 'timestamp without time zone', 'is_nullable': 'YES', 'column_default': 'CURRENT_TIMESTAMP'},
                {'column_name': 'descripcion', 'data_type': 'text', 'is_nullable': 'YES', 'column_default': None}
            ],
            'ventas': [
                {'column_name': 'id', 'data_type': 'integer', 'is_nullable': 'NO', 'column_default': 'nextval(\'ventas_id_seq\'::regclass)'},
                {'column_name': 'usuario_id', 'data_type': 'integer', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'producto_id', 'data_type': 'integer', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'cantidad', 'data_type': 'integer', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'precio_unitario', 'data_type': 'numeric', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'fecha_venta', 'data_type': 'timestamp without time zone', 'is_nullable': 'YES', 'column_default': 'CURRENT_TIMESTAMP'},
                {'column_name': 'descuento', 'data_type': 'numeric', 'is_nullable': 'YES', 'column_default': '0'}
            ],
            'mensajes': [
                {'column_name': 'id', 'data_type': 'integer', 'is_nullable': 'NO', 'column_default': 'nextval(\'mensajes_id_seq\'::regclass)'},
                {'column_name': 'remitente', 'data_type': 'character varying', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'destinatario', 'data_type': 'character varying', 'is_nullable': 'NO', 'column_default': None},
                {'column_name': 'asunto', 'data_type': 'character varying', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'contenido', 'data_type': 'text', 'is_nullable': 'YES', 'column_default': None},
                {'column_name': 'fecha_envio', 'data_type': 'timestamp without time zone', 'is_nullable': 'YES', 'column_default': 'CURRENT_TIMESTAMP'},
                {'column_name': 'leido', 'data_type': 'boolean', 'is_nullable': 'YES', 'column_default': 'false'}
            ]
        }
    
    def get_all_tables(self) -> List[str]:
        """Obtener lista de todas las tablas disponibles"""
        return list(self.mock_data.keys())
    
    def get_table_columns(self, table_name: str) -> List[Dict[str, Any]]:
        """Obtener información de las columnas de una tabla"""
        return self.table_columns.get(table_name, [])
    
    def get_table_data(self, table_name: str, page: int = 1, per_page: int = 50, 
                      search: str = None, sort_column: str = None, sort_direction: str = 'asc') -> Dict[str, Any]:
        """Obtener datos de una tabla con paginación, búsqueda y ordenamiento"""
        if table_name not in self.mock_data:
            return {'data': [], 'total': 0, 'columns': []}
        
        data = self.mock_data[table_name].copy()
        columns = self.get_table_columns(table_name)
        
        # Aplicar búsqueda
        if search:
            filtered_data = []
            search_lower = search.lower()
            for row in data:
                for value in row.values():
                    if search_lower in str(value).lower():
                        filtered_data.append(row)
                        break
            data = filtered_data
        
        # Aplicar ordenamiento
        if sort_column:
            reverse = sort_direction.lower() == 'desc'
            try:
                data.sort(key=lambda x: x.get(sort_column, ''), reverse=reverse)
            except:
                pass  # Si hay error en el ordenamiento, continuar sin ordenar
        
        total = len(data)
        
        # Aplicar paginación
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        paginated_data = data[start_idx:end_idx]
        
        return {
            'data': paginated_data,
            'total': total,
            'columns': columns,
            'page': page,
            'per_page': per_page,
            'total_pages': (total + per_page - 1) // per_page
        }
    
    def export_table_to_csv(self, table_name: str) -> BytesIO:
        """Exportar tabla completa a CSV"""
        if table_name not in self.mock_data:
            return None
        
        try:
            df = pd.DataFrame(self.mock_data[table_name])
            buffer = BytesIO()
            df.to_csv(buffer, index=False, encoding='utf-8')
            buffer.seek(0)
            return buffer
        except Exception as e:
            print(f"Error exportando {table_name} a CSV: {e}")
            return None
    
    def export_table_to_excel(self, table_name: str) -> BytesIO:
        """Exportar tabla completa a Excel"""
        if table_name not in self.mock_data:
            return None
        
        try:
            df = pd.DataFrame(self.mock_data[table_name])
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name=table_name, index=False)
            buffer.seek(0)
            return buffer
        except Exception as e:
            print(f"Error exportando {table_name} a Excel: {e}")
            return None

# Instancia global
mock_db = MockDatabase()

