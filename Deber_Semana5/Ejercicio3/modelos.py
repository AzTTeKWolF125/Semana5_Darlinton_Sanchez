class Tarea:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = "Pendiente"
        self.miembro = None

    def __str__(self):
        return f"{self.titulo} ({self.estado})"


class Miembro:
    def __init__(self, nombre, id_miembro):
        self.nombre = nombre
        self.id = id_miembro
        self.tareas = []

    def __str__(self):
        return self.nombre


class Equipo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.miembros = []
        self.tareas = []

    def __str__(self):
        return self.nombre
