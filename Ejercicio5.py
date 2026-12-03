#Nombre : Jesus David Valencia Torres
#Grupo : 213022_111
#Programa : Ingenieria en Sistemas
#Codigo fuente : autor propio


# Matriz con los nombres de los recursos y las horas trabajadas
# durante los cinco días de la semana.

matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 8, 8],
    ["Luis", 7, 7, 8, 8, 8],
    ["Maria", 10, 9, 9, 8, 8]
]


# Funcion para calcular el total de horas y clasificar la jornada
def calcular_jornada(recurso):

    nombre = recurso[0]

    # Sumar las horas trabajadas de lunes a viernes
    total_horas = sum(recurso[1:])

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total_horas, clasificacion


# Mostrar los resultados
print("REPORTE DE HORAS SEMANALES")
print("----------------------------------------")

for recurso in matriz:

    nombre, total, clasificacion = calcular_jornada(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("----------------------------------------")
