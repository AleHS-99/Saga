from django.contrib import admin
from .models import Departamento, Cargo 

# Register your models here.
@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ("id","name","id_externo","sincronizado_en")
    search_fields = ("name",)
    list_filter = ("sincronizado_en",)
    readonly_fields = ("sincronizado_en")

@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):
    list_display = ("id","name","id_externo","sincronizado_en")
    search_fields = ("name",)
    list_filter = ("sincronizado_en",)
    readonly_fields = ("sincronizado_en")