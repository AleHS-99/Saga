from rest_framework.routers import DefaultRouter
from .views import DepartamentoViewSet, CargoViewSet, CatalogoSyncViewSet

router = DefaultRouter()
router.register(r"departamentos", DepartamentoViewSet, basename='departamento')
router.register(r"cargos", CargoViewSet, basename='cargo')
router.register(r"sync", CatalogoSyncViewSet, basename="sync")

urlpatterns = router.urls
