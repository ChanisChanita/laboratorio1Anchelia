from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # Aquí puedes agregar más rutas si es necesario
]
