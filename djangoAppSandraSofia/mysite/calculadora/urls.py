from django.urls import path
from .views import sumar, restar, multiplicar

urlpatterns = [
    path('sumar/<int:num1>/<int:num2>/', sumar, name='sumar'),
    path('restar/<int:num1>/<int:num2>/', restar, name='restar'),
    path('multiplicar/<int:num1>/<int:num2>/', multiplicar, name='multiplicar'),
]
