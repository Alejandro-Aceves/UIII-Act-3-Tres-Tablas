from django.contrib import admin
from .models import Instrumento, Venta, DetalleVenta

@admin.register(Instrumento)
class InstrumentoAdmin(admin.ModelAdmin):
    list_display = ('id_instrumento', 'nombre', 'marca', 'modelo', 'precio_venta', 'cantidad_stock', 'categoria', 'fecha_ingreso')

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id_venta', 'fecha_venta', 'total_venta', 'no_transaccion', 'nombre_vendedor')

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('id_venta', 'id_instrumento', 'no_linea', 'cantidad', 'precio_unitario', 'subtotal')