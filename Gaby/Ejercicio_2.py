asistencias = [
("Matemáticas", "Aby", "2026-02-05"),
("Matemáticas", "Sayuri", "2026-02-05"),
("Física", "Liz", "2026-02-05"),
("Matemáticas", "Aby", "2026-02-06"),
("Física", "Vicente", "2026-02-06"),
("Física", "Omar", "2026-02-07")
]

alumnos_por_asignatura = {}
dias_por_alumno = {}

for registro in asistencias:
    asignatura = registro[0]
    alumno = registro[1]
    fecha = registro[2]

    if asignatura not in alumnos_por_asignatura:
        alumnos_por_asignatura[asignatura] = set()
    alumnos_por_asignatura[asignatura].add(alumno)

    if alumno not in dias_por_alumno:
        dias_por_alumno[alumno] = set()
    dias_por_alumno[alumno].add(fecha)


alumno_mayor_asistencia = ""
mayor_dias = 0

for alumno in dias_por_alumno:
    total = len(dias_por_alumno[alumno])
    if total > mayor_dias:
        mayor_dias = total
        alumno_mayor_asistencia = alumno


print("Alumnos por asignatura:", alumnos_por_asignatura)
print("Días asistidos por alumno:", dias_por_alumno)
print("Alumno con mayor asistencia:", alumno_mayor_asistencia, "con", mayor_dias, "días")
