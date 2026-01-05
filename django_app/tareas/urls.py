from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('agregar/', views.agregar_tarea, name='agregar_tarea'),
    path('tarea/<int:tarea_id>/', views.ver_tarea, name='ver_tarea'),
    path('tarea/<int:tarea_id>/editar/', views.editar_tarea, name='editar_tarea'),
    path('tarea/<int:tarea_id>/completar/', views.completar_tarea, name='completar_tarea'),
    path('tarea/<int:tarea_id>/eliminar/', views.eliminar_tarea, name='eliminar_tarea'),
    path('api/tareas/', views.api_tareas, name='api_tareas'),
    path('api/tarea/<int:tarea_id>/', views.api_tarea, name='api_tarea'),
]
