from modelos import Equipo, Miembro, Tarea

class SistemaTareas:
    def __init__(self):
        self.equipos = []

    def crear_equipo(self, nombre):
        if nombre:
            self.equipos.append(Equipo(nombre))

    def obtener_equipo(self, nombre):
        for e in self.equipos:
            if e.nombre == nombre:
                return e
        return None

    def agregar_miembro(self, nombre_equipo, nombre, id_miembro):
        equipo = self.obtener_equipo(nombre_equipo)
        if equipo:
            equipo.miembros.append(Miembro(nombre, id_miembro))

    def crear_tarea(self, nombre_equipo, titulo, descripcion):
        equipo = self.obtener_equipo(nombre_equipo)
        if equipo:
            equipo.tareas.append(Tarea(titulo, descripcion))

    def asignar_tarea(self, nombre_equipo, titulo_tarea, nombre_miembro):
        equipo = self.obtener_equipo(nombre_equipo)
        if not equipo:
            return

        tarea = next((t for t in equipo.tareas if t.titulo == titulo_tarea), None)
        miembro = next((m for m in equipo.miembros if m.nombre == nombre_miembro), None)

        if tarea and miembro:
            tarea.miembro = miembro
            miembro.tareas.append(tarea)

    def tareas_pendientes_equipo(self, nombre_equipo):
        equipo = self.obtener_equipo(nombre_equipo)
        if equipo:
            return [t for t in equipo.tareas if t.estado != "Completada"]
        return []
