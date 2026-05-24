
# Matriz con recursos y horas trabajadas
recursos = [
    ["Juan", 8, 9, 8, 10, 9],
    ["María", 7, 8, 8, 7, 8],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Ana", 9, 9, 8, 9, 8]
]

# Lista de días de la semana
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Función para calcular total de horas y clasificación
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion

# Mostrar resultados
print("REPORTE DE HORAS SEMANALES\n")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print("Recurso:", nombre)

    for i in range(len(dias)):
        print(dias[i] + ":", horas[i], "horas")

    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-----------------------------")