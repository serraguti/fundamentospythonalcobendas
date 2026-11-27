print("Calcular horas de trabajo")
print("Horas trabajadas: ")
horas = int(input())
print("Precio hora: ")
precio_hora = int(input())
importe = 0
horas_extra = 0
importe_extra = 0
if (horas > 36):
    #tenemos extras
    horas_extra = horas - 36
    importe_extra = (precio_hora + 2) * horas_extra
    importe = 36 * precio_hora + importe_extra
else:
    importe = horas * precio_hora
print("----------Informe factura--------")
print(f"Horas trabajadas: {horas}")
print(f"Horas extra: {horas_extra}")
print(f"Importe de horas extra: {importe_extra}")
print(f"Importe final: {importe}")
print("Fin de programa")