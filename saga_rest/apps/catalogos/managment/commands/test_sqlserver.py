from django.core.management.base import BaseCommand

from apps.catalogos.services.external_db import (
    get_connection,
    SQLServerConnectionError,
)

""" 
Smoke test- comando para verificar la conexión con la BD externa
Un managment command es una forma de ejecutar codigo python desde managa.py.
"""

class Command(BaseCommand):
    help = "Verifica la conexión a SQL Server (smoke test)"
    
    def handle(self, *args, **options):
        self.stdout.write("Verificando conexión a SQL Server...")
        
        try:
            with get_connection("zunpr") as conn:
                with conn.cursor() as cursor:
                    #Query trivial: cuenta cuantos departamentos existen
                    cursor.execute("SELECT COUNT(*) FROM dbo.n_unidad_org")
                    count = cursor.fetchone()[0]
                    
                    self.stdout.write(
                        self.style.SUCCESS(
                            f"Conexión OK, Departamentos en SQL Server: {count}"
                        )
                    )
                    
                    # Pruba un par de registros
                    cursor.execute(
                        "SELECT TOP 3 id_uorg, descripcion FROM dbo.n_unidad_org"
                    )
                    self.stdout.write("\nPrimeros 3 registros:")
                    for row in cursor.fetchall():
                        self.stdout.write(f"    {row[0]} -> {row[1]}")
        except SQLServerConnectionError as e:
            self.stdout.write(
                self.style.ERROR(
                    f"X, Error de conexión: {e}"
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(
                    f"X, Error inesperado: {e}"
                )
            )