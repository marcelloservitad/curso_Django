from django.contrib import admin
from .models import Categoria, Producto, MovimientoStock
# Register your models here.

class ProductoAdmin(admin.ModelAdmin):
    list_display= ('id','nombre', 'precio', 'stock','categoria')
    list_filter=('categoria','stock')
    search_fields=('nombre',)
    list_editable=('precio','stock')

class CategoriaAdmin(admin.ModelAdmin):
    list_display=('id','nombre')
    search_fields=('nombre',)

class MovimientoStockAdmin(admin.ModelAdmin):
    list_display=('fecha','producto','tipo','cantidad','usuario')
    list_filter=('tipo','fecha')
    search_fields=('producto__nombre','usuario__username',)
    readonly_fields=('fecha',)

admin.site.register(MovimientoStock, MovimientoStockAdmin)
admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Producto, ProductoAdmin)
