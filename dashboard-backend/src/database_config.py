import psycopg2
import psycopg2.extras
from typing import List, Dict, Any
import pandas as pd
from io import BytesIO

class PostgreSQLConnection:
    def __init__(self):
        self.connection_params = {
            'host': 'localhost',
            'port': 5432,
            'database': 'dashboard_demo',
            'user': 'dashboard_user',
            'password': 'dashboard123'
        }
    
    def get_connection(self):
        """Obtener conexión a PostgreSQL"""
        try:
            conn = psycopg2.connect(**self.connection_params)
            return conn
        except Exception as e:
            print(f"Error conectando a PostgreSQL: {e}")
            return None
    
    def get_all_tables(self) -> List[str]:
        """Obtener lista de todas las tablas en la base de datos"""
        conn = self.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public' 
                AND table_type = 'BASE TABLE'
                ORDER BY table_name;
            """)
            tables = [row[0] for row in cursor.fetchall()]
            cursor.close()
            conn.close()
            return tables
        except Exception as e:
            print(f"Error obteniendo tablas: {e}")
            if conn:
                conn.close()
            return []
    
    def get_table_columns(self, table_name: str) -> List[Dict[str, Any]]:
        """Obtener información de las columnas de una tabla"""
        conn = self.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            cursor.execute("""
                SELECT 
                    column_name,
                    data_type,
                    is_nullable,
                    column_default
                FROM information_schema.columns 
                WHERE table_name = %s 
                AND table_schema = 'public'
                ORDER BY ordinal_position;
            """, (table_name,))
            columns = cursor.fetchall()
            cursor.close()
            conn.close()
            return [dict(col) for col in columns]
        except Exception as e:
            print(f"Error obteniendo columnas de {table_name}: {e}")
            if conn:
                conn.close()
            return []
    
    def get_table_data(self, table_name: str, page: int = 1, per_page: int = 50, 
                      search: str = None, sort_column: str = None, sort_direction: str = 'asc') -> Dict[str, Any]:
        """Obtener datos de una tabla con paginación, búsqueda y ordenamiento"""
        conn = self.get_connection()
        if not conn:
            return {'data': [], 'total': 0, 'columns': []}
        
        try:
            cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            
            # Obtener columnas
            columns = self.get_table_columns(table_name)
            column_names = [col['column_name'] for col in columns]
            
            # Construir query base
            base_query = f"FROM {table_name}"
            where_clause = ""
            params = []
            
            # Añadir búsqueda si se proporciona
            if search:
                search_conditions = []
                for col in column_names:
                    search_conditions.append(f"{col}::text ILIKE %s")
                    params.append(f"%{search}%")
                where_clause = f"WHERE ({' OR '.join(search_conditions)})"
            
            # Contar total de registros
            count_query = f"SELECT COUNT(*) {base_query} {where_clause}"
            cursor.execute(count_query, params)
            total = cursor.fetchone()['count']
            
            # Construir query de datos
            order_clause = ""
            if sort_column and sort_column in column_names:
                direction = "DESC" if sort_direction.lower() == 'desc' else "ASC"
                order_clause = f"ORDER BY {sort_column} {direction}"
            
            offset = (page - 1) * per_page
            data_query = f"SELECT * {base_query} {where_clause} {order_clause} LIMIT %s OFFSET %s"
            data_params = params + [per_page, offset]
            
            cursor.execute(data_query, data_params)
            data = cursor.fetchall()
            
            cursor.close()
            conn.close()
            
            return {
                'data': [dict(row) for row in data],
                'total': total,
                'columns': columns,
                'page': page,
                'per_page': per_page,
                'total_pages': (total + per_page - 1) // per_page
            }
        except Exception as e:
            print(f"Error obteniendo datos de {table_name}: {e}")
            if conn:
                conn.close()
            return {'data': [], 'total': 0, 'columns': []}
    
    def export_table_to_csv(self, table_name: str) -> BytesIO:
        """Exportar tabla completa a CSV"""
        conn = self.get_connection()
        if not conn:
            return None
        
        try:
            # Usar pandas para exportar a CSV
            query = f"SELECT * FROM {table_name}"
            df = pd.read_sql_query(query, conn)
            
            # Crear buffer en memoria
            buffer = BytesIO()
            df.to_csv(buffer, index=False, encoding='utf-8')
            buffer.seek(0)
            
            conn.close()
            return buffer
        except Exception as e:
            print(f"Error exportando {table_name} a CSV: {e}")
            if conn:
                conn.close()
            return None
    
    def export_table_to_excel(self, table_name: str) -> BytesIO:
        """Exportar tabla completa a Excel"""
        conn = self.get_connection()
        if not conn:
            return None
        
        try:
            # Usar pandas para exportar a Excel
            query = f"SELECT * FROM {table_name}"
            df = pd.read_sql_query(query, conn)
            
            # Crear buffer en memoria
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name=table_name, index=False)
            buffer.seek(0)
            
            conn.close()
            return buffer
        except Exception as e:
            print(f"Error exportando {table_name} a Excel: {e}")
            if conn:
                conn.close()
            return None

# Instancia global
db_connection = PostgreSQLConnection()

