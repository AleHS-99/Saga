from django.core.management.base import BaseCommand

from apps.catalogos.services.sync import sincronizar_todo
from apps.catalogos.services.external_db import SQLServerConnectionError

class command(BaseCommand):
    help = "Sincroniza departamentos y cargos desde SQL Server"
    
    def add_arguments(self, parser):
        # Flags opcionales python manage.py sync_catalagos --solo-departamentos
        parser.add_argument(
            "--solo-departamentos",
            action="store_true",
            help="Sincroniza solo departamentos (omite cargos)"
        )
        parser.add_argument(
            "--solo-cargos",
            action="store_true",
            help="Sincroniza solo cargos (omite departamentos)"
        )
    
    def handle(self, *args, **options):
        self.stdout.write("Iniciando sincronización de catálogos...")
        
        try:
            if options["solo_departamentos"]:
                from apps.catalogos.services.sync import sincronizar_departamentos
                result = sincronizar_departamentos()
                self._print_result("Departamentos", result.as_dict())
            elif options["solo_cargos"]:
                from apps.catalogos.services.sync import sincronizar_cargos
                result = sincronizar_cargos()
                self._print_result("Cargos", result.as_dict())
            else:
                resumen = sincronizar_todo()
                self._print_result("Departamentos", resumen['departamentos'])
                self._print_result("Cargos", resumen['cargos'])
        except SQLServerConnectionError as e:
            self.stdout.write(
                self.style.ERROR(f"X, Error de conexión: {e}")
            )
        
    def _print_result(self, nombre, data):
        self.stdout.write(
            self.style.SUCCESS(
                f"{nombre}: {data['created']} creados,"
                f"{data['updated']} actualizados,"
                f"{data['deactivated']} desactivados,"
                + (f", {data['errors']} errores" if data['errors'] else "")
            )
        )

""" 
Imports locales dentro del handler porque si se hiciera global también se importaría sync.py que a su vez importa models.py
que importa ... Durante la inicialización de Django, los managment commands se importan antes que las appps estén creadas.
Los import locales evitan el AppRegistryNotReady.
"""