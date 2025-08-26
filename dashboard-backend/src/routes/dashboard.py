from flask import Blueprint, jsonify, request, send_file
from flask_cors import cross_origin
from src.database_config import db_connection
import io

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/tables', methods=['GET'])
@cross_origin()
def get_tables():
    """Obtener lista de todas las tablas"""
    try:
        tables = db_connection.get_all_tables()
        return jsonify({
            'success': True,
            'tables': tables
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@dashboard_bp.route('/tables/<table_name>/columns', methods=['GET'])
@cross_origin()
def get_table_columns(table_name):
    """Obtener columnas de una tabla específica"""
    try:
        columns = db_connection.get_table_columns(table_name)
        return jsonify({
            'success': True,
            'columns': columns
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@dashboard_bp.route('/tables/<table_name>/data', methods=['GET'])
@cross_origin()
def get_table_data(table_name):
    """Obtener datos de una tabla con paginación, búsqueda y ordenamiento"""
    try:
        # Obtener parámetros de query
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 50))
        search = request.args.get('search', None)
        sort_column = request.args.get('sort_column', None)
        sort_direction = request.args.get('sort_direction', 'asc')
        
        # Validar parámetros
        if page < 1:
            page = 1
        if per_page < 1 or per_page > 1000:
            per_page = 50
        if sort_direction not in ['asc', 'desc']:
            sort_direction = 'asc'
        
        result = db_connection.get_table_data(
            table_name=table_name,
            page=page,
            per_page=per_page,
            search=search,
            sort_column=sort_column,
            sort_direction=sort_direction
        )
        
        return jsonify({
            'success': True,
            **result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@dashboard_bp.route('/tables/<table_name>/export/csv', methods=['GET'])
@cross_origin()
def export_table_csv(table_name):
    """Exportar tabla a CSV"""
    try:
        buffer = db_connection.export_table_to_csv(table_name)
        if buffer is None:
            return jsonify({
                'success': False,
                'error': 'Error al exportar tabla'
            }), 500
        
        return send_file(
            buffer,
            as_attachment=True,
            download_name=f'{table_name}.csv',
            mimetype='text/csv'
        )
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@dashboard_bp.route('/tables/<table_name>/export/excel', methods=['GET'])
@cross_origin()
def export_table_excel(table_name):
    """Exportar tabla a Excel"""
    try:
        buffer = db_connection.export_table_to_excel(table_name)
        if buffer is None:
            return jsonify({
                'success': False,
                'error': 'Error al exportar tabla'
            }), 500
        
        return send_file(
            buffer,
            as_attachment=True,
            download_name=f'{table_name}.xlsx',
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@dashboard_bp.route('/health', methods=['GET'])
@cross_origin()
def health_check():
    """Verificar estado de la conexión a la base de datos"""
    try:
        tables = db_connection.get_all_tables()
        return jsonify({
            'success': True,
            'message': 'Conexión a base de datos exitosa',
            'tables_count': len(tables)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

