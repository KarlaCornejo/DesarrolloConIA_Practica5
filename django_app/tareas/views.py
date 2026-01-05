from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .models import Tarea
from .forms import TareaForm


def index(request):
    """Página principal - Lista de tareas"""
    tareas = Tarea.objects.all()
    return render(request, 'tareas/index.html', {'tareas': tareas})


def agregar_tarea(request):
    """Agregar nueva tarea"""
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea agregada exitosamente!')
            return redirect('index')
    else:
        form = TareaForm()
    
    return render(request, 'tareas/agregar.html', {'form': form})


def ver_tarea(request, tarea_id):
    """Ver detalles de una tarea"""
    tarea = get_object_or_404(Tarea, id=tarea_id)
    return render(request, 'tareas/tarea.html', {'tarea': tarea})


def editar_tarea(request, tarea_id):
    """Editar una tarea existente"""
    tarea = get_object_or_404(Tarea, id=tarea_id)
    
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada exitosamente!')
            return redirect('ver_tarea', tarea_id=tarea.id)
    else:
        form = TareaForm(instance=tarea)
    
    return render(request, 'tareas/editar.html', {'form': form, 'tarea': tarea})


def completar_tarea(request, tarea_id):
    """Marcar tarea como completada o no completada"""
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.completada = not tarea.completada
    tarea.save()
    messages.success(request, 'Estado de tarea actualizado!')
    return redirect('index')


def eliminar_tarea(request, tarea_id):
    """Eliminar una tarea"""
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    messages.success(request, 'Tarea eliminada exitosamente!')
    return redirect('index')


# API REST
def api_tareas(request):
    """API endpoint para obtener todas las tareas"""
    tareas = Tarea.objects.all()
    data = [{
        'id': t.id,
        'titulo': t.titulo,
        'descripcion': t.descripcion,
        'completada': t.completada,
        'fecha_creacion': t.fecha_creacion.isoformat()
    } for t in tareas]
    return JsonResponse(data, safe=False)


def api_tarea(request, tarea_id):
    """API endpoint para obtener una tarea específica"""
    tarea = get_object_or_404(Tarea, id=tarea_id)
    data = {
        'id': tarea.id,
        'titulo': tarea.titulo,
        'descripcion': tarea.descripcion,
        'completada': tarea.completada,
        'fecha_creacion': tarea.fecha_creacion.isoformat()
    }
    return JsonResponse(data)
