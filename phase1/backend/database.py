"""
Database utility functions
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Any
from config import RDS_CONFIG, TABLE_METADATA


def get_db_connection(database: str):
    """Create database connection"""
    try:
        conn = psycopg2.connect(
            host=RDS_CONFIG['host'],
            port=RDS_CONFIG['port'],
            user=RDS_CONFIG['user'],
            password=RDS_CONFIG['password'],
            database=database
        )
        return conn
    except Exception as e:
        raise Exception(f"Database connection failed: {str(e)}")


def get_available_tables(database: str) -> List[str]:
    """Get list of tables in database"""
    try:
        conn = get_db_connection(database)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_type = 'BASE TABLE'
            ORDER BY table_name
        """)
        
        tables = [row[0] for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return tables
        
    except Exception as e:
        raise Exception(f"Failed to get tables: {str(e)}")


def get_table_schema(database: str, table_name: str) -> Dict[str, Any]:
    """Get detailed schema for a table"""
    try:
        conn = get_db_connection(database)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get columns
        cursor.execute("""
            SELECT 
                column_name,
                data_type,
                is_nullable,
                column_default
            FROM information_schema.columns
            WHERE table_schema = 'public' 
            AND table_name = %s
            ORDER BY ordinal_position
        """, (table_name,))
        
        columns = cursor.fetchall()
        
        # Get primary keys
        cursor.execute("""
            SELECT a.attname
            FROM pg_index i
            JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attnum = ANY(i.indkey)
            WHERE i.indrelid = %s::regclass AND i.indisprimary
        """, (table_name,))
        
        primary_keys = [row['attname'] for row in cursor.fetchall()]
        
        # Get foreign keys
        cursor.execute("""
            SELECT
                kcu.column_name,
                ccu.table_name AS foreign_table_name,
                ccu.column_name AS foreign_column_name
            FROM information_schema.table_constraints AS tc
            JOIN information_schema.key_column_usage AS kcu
                ON tc.constraint_name = kcu.constraint_name
            JOIN information_schema.constraint_column_usage AS ccu
                ON ccu.constraint_name = tc.constraint_name
            WHERE tc.constraint_type = 'FOREIGN KEY' 
            AND tc.table_name = %s
        """, (table_name,))
        
        foreign_keys = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        # Get metadata
        metadata = TABLE_METADATA.get(database, {}).get(table_name, {})
        
        schema_info = {
            'table_name': table_name,
            'description': metadata.get('description', ''),
            'columns': [],
            'primary_keys': primary_keys,
            'foreign_keys': foreign_keys
        }
        
        for col in columns:
            column_info = {
                'name': col['column_name'],
                'type': col['data_type'],
                'nullable': col['is_nullable'] == 'YES',
                'default': col['column_default'],
                'is_primary_key': col['column_name'] in primary_keys,
                'description': metadata.get('columns', {}).get(col['column_name'], '')
            }
            schema_info['columns'].append(column_info)
        
        return schema_info
        
    except Exception as e:
        raise Exception(f"Failed to get schema: {str(e)}")


def get_all_schemas(database: str) -> Dict[str, Any]:
    """Get schemas for all tables"""
    try:
        tables = get_available_tables(database)
        schemas = {}
        
        for table in tables:
            schemas[table] = get_table_schema(database, table)
        
        return schemas
        
    except Exception as e:
        raise Exception(f"Failed to get schemas: {str(e)}")


def execute_query(database: str, query: str) -> Dict[str, Any]:
    """Execute SQL query and return results"""
    try:
        conn = get_db_connection(database)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute(query)
        
        if cursor.description:
            results = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            rows = [dict(row) for row in results]
            
            response = {
                'success': True,
                'columns': columns,
                'rows': rows,
                'row_count': len(rows)
            }
        else:
            conn.commit()
            response = {
                'success': True,
                'message': 'Query executed successfully',
                'rows_affected': cursor.rowcount
            }
        
        cursor.close()
        conn.close()
        return response
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


def validate_query(query: str) -> Dict[str, Any]:
    """Validate SQL query (read-only)"""
    query_lower = query.lower().strip()
    
    # Block dangerous operations
    dangerous = ['drop', 'truncate', 'delete', 'update', 'insert', 'alter', 'create']
    
    for keyword in dangerous:
        if keyword in query_lower:
            return {
                'valid': False,
                'error': f'Query contains dangerous operation: {keyword}. Only SELECT queries allowed.'
            }
    
    if not query_lower.startswith('select'):
        return {
            'valid': False,
            'error': 'Only SELECT queries are allowed'
        }
    
    return {'valid': True}
