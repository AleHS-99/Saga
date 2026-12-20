import django_filters
from apps.catalogos.models import Departamento, Cargo

class DepartamentoFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    
    class Meta:
        model = Departamento
        fields = ["id_externo"]
        
class CargoFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
        
    class Meta:
        model = Cargo
        fields = ["id_externo"]