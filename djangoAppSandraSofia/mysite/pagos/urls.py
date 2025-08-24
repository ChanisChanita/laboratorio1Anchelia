from django.urls import path
from .views import calcular_pago

urlpatterns = [
    path('calcular_pago/<str:pago_por_hora>/<int:horas_trabajadas>/', calcular_pago, name='calcular_pago'),
]
