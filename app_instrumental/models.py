from django.db import models

# ==========================================
# MODELO: INSTRUMENTO
# ==========================================
class Instrumento(models.Model):
    id_instrumento = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    marca = models.CharField(max_length=255)
    modelo = models.CharField(max_length=255)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad_stock = models.IntegerField()
    categoria = models.CharField(max_length=255)
    fecha_ingreso = models.DateField()

    def __str__(self):
        return self.nombre

# ==========================================
# MODELO: VENTA  (dejado para futura implementación)
# ==========================================
class Venta(models.Model):
    id_venta = models.AutoField(primary_key=True)
    fecha_venta = models.DateField()
    total_venta = models.DecimalField(max_digits=10, decimal_places=2)
    iva_aplicado = models.DecimalField(max_digits=5, decimal_places=2)
    no_transaccion = models.CharField(max_length=255)
    nombre_vendedor = models.CharField(max_length=255)
    registro_caja = models.CharField(max_length=255)

    def __str__(self):
        return f"Venta {self.id_venta} - {self.fecha_venta}"

# ==========================================
# MODELO: DETALLE_VENTA  (dejado para futura implementación)
# ==========================================
class DetalleVenta(models.Model):
    id_venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    id_instrumento = models.ForeignKey(Instrumento, on_delete=models.CASCADE)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    costo_instrumento = models.DecimalField(max_digits=10, decimal_places=2)
    no_linea = models.IntegerField()
    nota_detalle = models.CharField(max_length=255, blank=True, null=True)
    porcentaje_descuento_item = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    class Meta:
        unique_together = ('id_venta', 'no_linea')

    def __str__(self):
        return f"Detalle Venta {self.id_venta.id_venta} - Línea {self.no_linea}"