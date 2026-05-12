ESTUDIANTES = {
    "123": "Gabriel Rodríguez",
    "456": "Elena Luna",
    "789": "Carlos Pérez",
    "101": "Ana García",
    "202": "Luis Morales"
}

ASIGNATURAS = [
    "Matemáticas",
    "Programación",
    "Bases de Datos",
    "Inglés"
]

def buscar_estudiante(documento):
    return ESTUDIANTES.get(documento)

def validar_nota(valor):

    try:
        valor = float(valor)
        return 0 <= valor <= 5

    except:
        return False
    
def validar_asistencia(valor):

    try:
        valor = float(valor)
        return 0 <= valor <= 100

    except:
        return False


def calcular_estado(notas, asistencia):

    promedio = sum(notas) / len(notas)

    if asistencia < 80:
        return promedio, "Reprobó por inasistencia", "red"

    elif promedio >= 3:
        return promedio, "Aprobado", "green"

    else:
        return promedio, "Reprobó por nota", "red"