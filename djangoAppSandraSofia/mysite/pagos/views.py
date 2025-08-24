from django.shortcuts import render
from django.http import HttpResponse

def calcular_pago(request, pago_por_hora, horas_trabajadas):
    pago_por_hora = float(pago_por_hora)  # Convertir a float

    if horas_trabajadas <= 40:
        pago_semanal = pago_por_hora * horas_trabajadas
    else:
        horas_excedentes = horas_trabajadas - 40
        pago_semanal = (pago_por_hora * 40) + (pago_por_hora * 2 * horas_excedentes)

    return HttpResponse(f"El pago semanal es: S/{pago_semanal:.2f}")
