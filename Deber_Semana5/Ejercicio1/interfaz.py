import tkinter as tk
from tkinter import ttk
from logica import Biblioteca

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Biblioteca")
        self.root.geometry("900x500")

        self.biblioteca = Biblioteca()

        menu = tk.Frame(root, bg="#2c2c2c", width=200)
        menu.pack(side="left", fill="y")

        self.contenido = tk.Frame(root, padx=20, pady=20)
        self.contenido.pack(side="right", expand=True, fill="both")

        botones = [
            ("Agregar Libro", self.vista_libro),
            ("Registrar Usuario", self.vista_usuario),
            ("Prestar Libro", self.vista_prestar),
            ("Devolver Libro", self.vista_devolver),
            ("Ver Información", self.vista_info)
        ]

        for t, c in botones:
            tk.Button(menu, text=t, command=c, fg="white", bg="#333").pack(fill="x", pady=5)

        self.vista_libro()

    def limpiar(self):
        for w in self.contenido.winfo_children():
            w.destroy()

    def vista_libro(self):
        self.limpiar()
        tk.Label(self.contenido, text="Agregar nuevo libro", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Título del libro").pack()
        titulo = tk.Entry(self.contenido)
        titulo.pack()

        tk.Label(self.contenido, text="Autor del libro").pack()
        autor = tk.Entry(self.contenido)
        autor.pack()

        tk.Label(self.contenido, text="ISBN").pack()
        isbn = tk.Entry(self.contenido)
        isbn.pack()

        tk.Button(self.contenido, text="Agregar libro",
                  command=lambda: self.biblioteca.agregar_libro(
                      titulo.get(), autor.get(), isbn.get()
                  )).pack(pady=10)

    def vista_usuario(self):
        self.limpiar()
        tk.Label(self.contenido, text="Registrar usuario", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Nombre del usuario").pack()
        nombre = tk.Entry(self.contenido)
        nombre.pack()

        tk.Label(self.contenido, text="ID del usuario").pack()
        id_usuario = tk.Entry(self.contenido)
        id_usuario.pack()

        tk.Button(self.contenido, text="Registrar usuario",
                  command=lambda: self.biblioteca.registrar_usuario(
                      nombre.get(), id_usuario.get()
                  )).pack(pady=10)

    def vista_prestar(self):
        self.limpiar()
        tk.Label(self.contenido, text="Prestar libro", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Seleccione el libro").pack()
        libro = ttk.Combobox(self.contenido, values=[l.titulo for l in self.biblioteca.libros])
        libro.pack()

        tk.Label(self.contenido, text="Seleccione el usuario").pack()
        usuario = ttk.Combobox(self.contenido, values=[u.nombre for u in self.biblioteca.usuarios])
        usuario.pack()

        tk.Button(self.contenido, text="Prestar",
                  command=lambda: self.biblioteca.prestar_libro(
                      libro.get(), usuario.get()
                  )).pack(pady=10)

    def vista_devolver(self):
        self.limpiar()
        tk.Label(self.contenido, text="Devolver libro", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Título del libro").pack()
        libro = tk.Entry(self.contenido)
        libro.pack()

        tk.Label(self.contenido, text="Usuario").pack()
        usuario = ttk.Combobox(self.contenido, values=[u.nombre for u in self.biblioteca.usuarios])
        usuario.pack()

        tk.Button(self.contenido, text="Devolver",
                  command=lambda: self.biblioteca.devolver_libro(
                      libro.get(), usuario.get()
                  )).pack(pady=10)

    def vista_info(self):
        self.limpiar()
        tk.Label(self.contenido, text="Listado de libros", font=("Arial", 16)).pack(pady=10)

        lista = tk.Listbox(self.contenido, width=60)
        lista.pack()

        for l in self.biblioteca.libros:
            lista.insert("end", l)
