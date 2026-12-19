from django.db import models

# Create your models here.
class CatalogoModel(models.Model):
    id_externo = models.IntegerField(
        unique=True,
        null=True,
        blank=True,
        help_text="id de la base de datos externa (SQL Server)",
    )
    name = models.CharField(max_length=150, unique=True)
    activo = models.BooleanField(default=True, db_index=True)
    sincronizado_en = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True # Clave: no genera tabla, solo proporciona campos
    
class Departamento(CatalogoModel):
    class Meta:
        db_table = 'departamento'
        
class Cargo(CatalogoModel):
    class Meta:
        db_table = "cargo"