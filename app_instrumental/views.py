from django.shortcuts import render, redirect, get_object_or_404
from .models import Instrumento
from django.utils import timezone

def inicio_instrumental(request):
    return render(request, 'inicio.html')

def agregar_instrumento(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        precio_venta = request.POST.get('precio_venta') or 0
        cantidad_stock = request.POST.get('cantidad_stock') or 0
        categoria = request.POST.get('categoria')
        fecha_ingreso = request.POST.get('fecha_ingreso') or timezone.now().date()

        instrumento = Instrumento.objects.create(
            nombre=nombre,
            marca=marca,
            modelo=modelo,
            precio_venta=precio_venta,
            cantidad_stock=cantidad_stock,
            categoria=categoria,
            fecha_ingreso=fecha_ingreso
        )
        return redirect('ver_instrumento')
    return render(request, 'instrumentos/agregar_instrumento.html')

def ver_instrumento(request):
    instrumentos = Instrumento.objects.all()
    return render(request, 'instrumentos/ver_instrumento.html', {'instrumentos': instrumentos})

def actualizar_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    return render(request, 'instrumentos/actualizar_instrumento.html', {'instrumento': instrumento})

def realizar_actualizacion_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    if request.method == 'POST':
        instrumento.nombre = request.POST.get('nombre')
        instrumento.marca = request.POST.get('marca')
        instrumento.modelo = request.POST.get('modelo')
        instrumento.precio_venta = request.POST.get('precio_venta') or instrumento.precio_venta
        instrumento.cantidad_stock = request.POST.get('cantidad_stock') or instrumento.cantidad_stock
        instrumento.categoria = request.POST.get('categoria')
        instrumento.fecha_ingreso = request.POST.get('fecha_ingreso') or instrumento.fecha_ingreso
        instrumento.save()
        return redirect('ver_instrumento')
    return redirect('actualizar_instrumento', id=id)

def borrar_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    if request.method == 'POST':
        instrumento.delete()
        return redirect('ver_instrumento')
    return render(request, 'instrumentos/borrar_instrumento.html', {'instrumento': instrumento})