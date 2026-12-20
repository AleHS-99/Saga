from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.catalogos.models import Departamento, Cargo
from apps.core.permissions import IsSuperUser
from .serializers import DepartamentoSerializer, CargoSerializer, SyncResultSerializer, SyncResponseSerializer
from .filters import DepartamentoFilter, CargoFilter

""" 
Los viewsets agrupan las opciones CRUD en una clase, compartiendo queryset, serializers y permisos
en una sola clase. En el django clásico se tendría una clase por operación.
viewsets:
- APIView -> se defie cada método a mano (get, post ...)
- GenericAPIView -> mezcla ListModelMixin, CreateModelMixin, etc para armar a la carta
- ViewSet -> Agrupa CRUD sin rutas definidas aún.
- ModelViewSet -> ViewSet + las 5 operaciones CRUD ya armadas
- ReadOnlyModelViewSet -> solo list + retrieve
"""

class DepartamentoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer
    permission_classes = [IsAuthenticated]
    
    #filtrado
    filterset_class = DepartamentoFilter
    
    #Búsqueda textual
    search_fields = ["name"]
    
    #Ordenamiento
    ordering_fields = ['name', "id_externo"]
    ordering = ['name']
    
class CargoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Cargo.objects.all()
    serializer_class = CargoSerializer
    permission_classes = [IsAuthenticated]
    
    #filtrado
    filterset_class = CargoFilter
    
    #Búsqueda textual
    search_fields = ["name"]
    
    #Ordenamiento
    ordering_fields = ['name', "id_externo"]
    ordering = ['name']
    
from rest_framework.decorators import action

class CatalogoSyncViewSet(viewsets.ViewSet):
    """
    Endpoints administrativos para operaciones de mantenimiento de los catálogos.
    """
    permission_classes = [IsAuthenticated, IsSuperUser]

    def _ejecutar_sync(self, fn):
        """Ejecuta una función de sync y normaliza la respuesta/errores."""
        from apps.catalogos.services.external_db import SQLServerConnectionError
        try:
            resultado = fn()
        except SQLServerConnectionError as e:
            return Response(
                {"detail": f"Error de conexión con la BD externa: {e}"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response(
            SyncResultSerializer(resultado.as_dict()).data,
            status=status.HTTP_200_OK,
        )

    @action(detail=False, methods=["post"], url_path="departamentos")
    def sync_departamentos(self, request):
        from apps.catalogos.services.sync import sincronizar_departamentos
        return self._ejecutar_sync(sincronizar_departamentos)

    @action(detail=False, methods=["post"], url_path="cargos")
    def sync_cargos(self, request):
        from apps.catalogos.services.sync import sincronizar_cargos
        return self._ejecutar_sync(sincronizar_cargos)

    @action(detail=False, methods=["post"], url_path="todo")
    def sync_todo(self, request):
        """Sincroniza ambos catálogos. Equivalente al comando semanal."""
        from apps.catalogos.services.sync import sincronizar_todo
        from apps.catalogos.services.external_db import SQLServerConnectionError
        try:
            resultado = sincronizar_todo()
        except SQLServerConnectionError as e:
            return Response(
                {"detail": f"Error de conexión con la BD externa: {e}"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response(
            SyncResponseSerializer(resultado).data,
            status=status.HTTP_200_OK,
        )
    