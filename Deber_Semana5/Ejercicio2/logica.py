from modelos import Curso, Estudiante

class SistemaCursos:
    def __init__(self):
        self.cursos = []
        self.estudiantes = []

    def agregar_curso(self, nombre, codigo, capacidad):
        self.cursos.append(Curso(nombre, codigo, int(capacidad)))

    def registrar_estudiante(self, nombre, matricula):
        self.estudiantes.append(Estudiante(nombre, matricula))

    def inscribir(self, nombre_curso, nombre_estudiante):
        curso = next((c for c in self.cursos if c.nombre == nombre_curso), None)
        estudiante = next((e for e in self.estudiantes if e.nombre == nombre_estudiante), None)

        if curso and estudiante and len(curso.estudiantes) < curso.capacidad:
            curso.estudiantes.append(estudiante)
            estudiante.cursos.append(curso)

    def dar_baja(self, nombre_curso, nombre_estudiante):
        curso = next((c for c in self.cursos if c.nombre == nombre_curso), None)
        estudiante = next((e for e in self.estudiantes if e.nombre == nombre_estudiante), None)

        if curso and estudiante:
            curso.estudiantes.remove(estudiante)
            estudiante.cursos.remove(curso)
