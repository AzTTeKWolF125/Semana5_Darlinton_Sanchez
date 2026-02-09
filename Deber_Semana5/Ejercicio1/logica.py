from modelos import Libro, Usuario

class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

    def agregar_libro(self, titulo, autor, isbn):
        self.libros.append(Libro(titulo, autor, isbn))

    def registrar_usuario(self, nombre, id_usuario):
        self.usuarios.append(Usuario(nombre, id_usuario))

    def prestar_libro(self, titulo, nombre_usuario):
        libro = next((l for l in self.libros if l.titulo == titulo and l.disponible), None)
        usuario = next((u for u in self.usuarios if u.nombre == nombre_usuario), None)

        if libro and usuario:
            libro.disponible = False
            usuario.libros.append(libro)

    def devolver_libro(self, titulo, nombre_usuario):
        usuario = next((u for u in self.usuarios if u.nombre == nombre_usuario), None)
        if usuario:
            libro = next((l for l in usuario.libros if l.titulo == titulo), None)
            if libro:
                libro.disponible = True
                usuario.libros.remove(libro)

    def libros_disponibles(self):
        return [l for l in self.libros if l.disponible]

    def libros_usuario(self, nombre_usuario):
        usuario = next((u for u in self.usuarios if u.nombre == nombre_usuario), None)
        return usuario.libros if usuario else []
