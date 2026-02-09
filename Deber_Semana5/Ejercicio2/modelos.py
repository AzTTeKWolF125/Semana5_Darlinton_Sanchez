class Curso:
    def __init__(self, nombre, codigo, capacidad):
        self.nombre = nombre
        self.codigo = codigo
        self.capacidad = capacidad
        self.estudiantes = []

    def __str__(self):
        return f"{self.nombre} ({len(self.estudiantes)}/{self.capacidad})"


class Estudiante:
    def __init__(self, nombre, matricula):
        self.nombre = nombre
        self.matricula = matricula
        self.cursos = []

    def __str__(self):
        return self.nombre
