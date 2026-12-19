"""
Servicio de sincronización con la BD Externa

Este módulo es el UNICO lugar del proyceto que decide como traducir los registros
de SQL Server a los modelos locales de Django.
"""
import logging
from dataclasses import dataclass, asdict

from django.db import IntegrityError, transaction
from apps.catalogos.models import Departamento, Cargo
from .external_db import get_connection

logger = logging.getLogger(__name__)

@dataclass
class SyncResult:
    "Resumen de una operación de sincronización"
    created: int = 0
    updated: int = 0
    deactivated: int = 0
    errors: int = 0
    
    @property
    def total(self)-> int:
        return self.created + self.updated + self.deactivated + self.errors
    
    def as_dict(self)-> dict:
        return {**asdict(self), "total":self.total}
    
def _fetch_departamentos() -> list[tuple[int,str]]:
    """Lee las tablas de la Base de datos externa"""
    query = "SELECT id_uorg, descripcion FROM dbo.n_unidad_org"
    with get_connection("zunpr") as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)
            return [(row[0], row[1]) for row in cursor.fetchall()]
        
def _fetch_cargos() -> list[tuple[int,str]]:
    """Lee las tablas de la Base de datos externa"""
    query = "SELECT id_cargos, descripcion FROM dbo.n_cargos"
    with get_connection("zunpr") as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)
            return [(row[0], row[1]) for row in cursor.fetchall()]        

@transaction.atomic
def sincronizar_departamentos() -> SyncResult:
    """ 
    Sincroniza los departamentos desde SQL Server
    Reglas:
    -Match por id_externo
    -Si no existe localmente -> se crea.
    -Si existe -> se actualiza el nombre y se marca activo.
    -Si existe localmente pero ya no en SQL Server -> se marca inactivo.
    """
    result = SyncResult()
    rows = _fetch_departamentos()
    seen_ids = set()
    
    for id_externo, descripcion in rows:
        seen_ids.add(id_externo)
        try:
            with transaction.atomic():
                _, created = Departamento.objects.update_or_create(
                    id_externo=id_externo,
                    defaults={
                        "name":descripcion,
                        "activo":True,
                    },
                )
                if created:
                    result.created +=1
                else:
                    result.updated +=1
        except IntegrityError as e:
            logger.warning("Conflicto al sincronizar departamento id_externo=%s (%s): %s",id_externo, descripcion, e)
            result.errors += 1
        
    # Marcar como inactivos los que ya no estan en SQL Server
    result.deactivated = (
        Departamento.objects
        .filter(activo=True)
        .exclude(id_externo__in=seen_ids)
        .update(activo=False)
    )
        
    logger.info(f"Sincronización de departamentos: {result.as_dict()}")
    return result

@transaction.atomic
def sincronizar_cargos() -> SyncResult:
    """ 
    Igual que departamentos pero para el cargo
    """
    result = SyncResult()
    rows = _fetch_cargos()
    seen_ids = set()
    
    for id_externo, descripcion in rows:
        seen_ids.add(id_externo)
        try:
            with transaction.atomic():
                _, created = Cargo.objects.update_or_create(
                    id_externo=id_externo,
                    defaults={
                        "name":descripcion,
                        "activo":True,
                    },
                )
                if created:
                    result.created +=1
                else:
                    result.updated +=1
        except IntegrityError as e:
            logger.warning("Conflicto al sincronizar cargo id_externo=%s (%s): %s",id_externo, descripcion, e)
            result.errors += 1
        
    # Marcar como inactivos los que ya no estan en SQL Server
    result.deactivated = (
        Cargo.objects
        .filter(activo=True)
        .exclude(id_externo__in=seen_ids)
        .update(activo=False)
    )
        
    logger.info(f"Sincronización de cargos: {result.as_dict()}")
    return result

def sincronizar_todo() -> dict:
    """Sincroniza departamentos y cargos. Devuelve resumen combinado"""
    return{
        "departamentos": sincronizar_departamentos().as_dict(),
        "cargos": sincronizar_cargos().as_dict(),
    }
    
""" 
Un dataclass es una clase de datos tipada. SyncResult crea el objeto dcon todos los campos en 0.
Tipado: result.created te lo autocompleta el editor mientras que un dict result["created"] teines que recordarlo.
Métodos utiles: total() es la lógica del resumen, n del consumidor.
Documenta el contrato. AL ver el dataclass, sabes exactamente que devuelve el servvicio.

@transaction.atomic
Envuelve toda la funcion en una transacción de BD. Si algo lanza excepción, todo se revierte.
"""