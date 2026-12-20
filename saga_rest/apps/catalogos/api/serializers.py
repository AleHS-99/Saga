from rest_framework import serializers
from apps.catalogos.models import Departamento, Cargo

""" 
Serializers es la capa de traducción entre el front y el back
Los modelos son objetos python mientras que los clientes http requieren JSON plano.
Los serializers se encargan de traducir en ambas direcciones.
"""

class DepartamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departamento
        fields = ['id','id_externo','name','sincronizado_en']
        read_only_fields = ['id','sincronizado_en']

class CargoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cargo
        fields = ['id','id_externo','name','sincronizado_en']
        read_only_fields = ['id','sincronizado_en']

""" 
Cuando se tiene un endpoint que devuelve datos estructurados, DRF se beneficia de un serializer ya que 
documenta la respuesta en Swagger automaticamente.
Valida que devuelve lo que prometes.
Formato consistente con el resto de la API.
"""

class SyncResultSerializer(serializers.Serializer):
    """ 
    Resultado de una operación de sincronización.
    No es un ModelSerializer porque no mapea a un modelo es un DTO (Data Transfer Objects).
    """
    created = serializers.IntegerField(read_only=True)
    updated = serializers.IntegerField(read_only=True)
    deactivated = serializers.IntegerField(read_only=True)
    errors = serializers.IntegerField(read_only=True)
    total = serializers.IntegerField(read_only=True)

class SyncResponseSerializer(serializers.Serializer):
    """Respuesta del endpoint /sync/"""
    departamentos = SyncResultSerializer(read_only=True)
    cargos = SyncResultSerializer(read_only=True)

