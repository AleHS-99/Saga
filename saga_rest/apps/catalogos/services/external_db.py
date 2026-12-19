"""
Cliente de conexión a SQL Server
Este módulo es el UNICO lugar del proyecto que importa mssql y conoce el esquema de la base de datos externa.
Todo lo demás lo hace a través de funciones de este módulo.
"""

from contextlib import contextmanager
from django.conf import settings
import mssql_python

class SQLServerConnectionError(Exception):
    """Error al conectar o ejecutar en SQL Server."""
    pass

def _build_zunpr_connection_string() -> str:
    "Construye el connection string a partir del settings para la base de datos ZunPR"
    config = settings.SQLSERVER_CONFIG
    
    if not config["host"] or not config["zunpr"]:
        raise SQLServerConnectionError(
            "Faltan datos de conexió a SQL Server. "
            "Verifica SQLSERVER_HOST y SQLSERVER_DATABASE en tus variables de entorno"
        )
    
    return (
        f"Server={config['host']},{config['port']};"
        f"Database={config['zunpr']};"
        f"uid={config['user']};"
        f"pwd={config['password']};"
    )

@contextmanager   
def get_connection(db="zunpr"):
    """
    Context manager que entrega una conexión a SQL Server
    Uso:
    with get_conection(db) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Select ..")
            rows = cursor.fetchall()
    La conexión se cierra de forma automatica al salir del bloque, incluso si hay una excepción.
    """
    string = None
    if db == "zunpr":
        string = _build_zunpr_connection_string()
    conn = None
    try:
        conn = mssql_python.connect(string)
        yield conn
    except mssql_python.Error as e:
        raise SQLServerConnectionError(f"Error de SQL Server: {e}") from e
    finally:
        if conn is not None:
            conn.close()