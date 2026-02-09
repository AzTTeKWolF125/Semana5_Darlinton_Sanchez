import tkinter as tk
from tkinter import ttk
from logica import SistemaCursos

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Cursos")
        self.root.geometry("900x500")

        self.sistema = SistemaCursos()

        menu = tk.Frame(root, width=200, bg="#2c2c2c")
        menu.pack(side="left", fill="y")

        self.contenido = tk.Frame(root, padx=20, pady=20)
        self.contenido.pack(side="right", expand=True, fill="both")

        botones = [
            ("Agregar Curso", self.vista_curso),
            ("Registrar Estudiante", self.vista_estudiante),
            ("Inscribir", self.vista_inscribir),
            ("Dar Baja", self.vista_baja),
            ("Ver Información", self.vista_info)
        ]

        for t, c in botones:
            tk.Button(menu, text=t, command=c, fg="white", bg="#333").pack(fill="x", pady=5)

        self.vista_curso()

    def limpiar(self):
        for w in self.contenido.winfo_children():
            w.destroy()

    def vista_curso(self):
        self.limpiar()
        tk.Label(self.contenido, text="Agregar curso", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Nombre del curso").pack()
        nombre = tk.Entry(self.contenido)
        nombre.pack()

        tk.Label(self.contenido, text="Código del curso").pack()
        codigo = tk.Entry(self.contenido)
        codigo.pack()

        tk.Label(self.contenido, text="Capacidad máxima").pack()
        capacidad = tk.Entry(self.contenido)
        capacidad.pack()

        tk.Button(self.contenido, text="Agregar curso",
                  command=lambda: self.sistema.agregar_curso(
                      nombre.get(), codigo.get(), capacidad.get()
                  )).pack(pady=10)

    def vista_estudiante(self):
        self.limpiar()
        tk.Label(self.contenido, text="Registrar estudiante", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Nombre del estudiante").pack()
        nombre = tk.Entry(self.contenido)
        nombre.pack()

        tk.Label(self.contenido, text="Matrícula").pack()
        matricula = tk.Entry(self.contenido)
        matricula.pack()

        tk.Button(self.contenido, text="Registrar estudiante",
                  command=lambda: self.sistema.registrar_estudiante(
                      nombre.get(), matricula.get()
                  )).pack(pady=10)

    def vista_inscribir(self):
        self.limpiar()
        tk.Label(self.contenido, text="Inscribir estudiante", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Curso").pack()
        curso = ttk.Combobox(self.contenido, values=[c.nombre for c in self.sistema.cursos])
        curso.pack()

        tk.Label(self.contenido, text="Estudiante").pack()
        estudiante = ttk.Combobox(self.contenido, values=[e.nombre for e in self.sistema.estudiantes])
        estudiante.pack()

        tk.Button(self.contenido, text="Inscribir",
                  command=lambda: self.sistema.inscribir(
                      curso.get(), estudiante.get()
                  )).pack(pady=10)

    def vista_baja(self):
        self.limpiar()
        tk.Label(self.contenido, text="Dar de baja", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Curso").pack()
        curso = ttk.Combobox(self.contenido, values=[c.nombre for c in self.sistema.cursos])
        curso.pack()

        tk.Label(self.contenido, text="Estudiante").pack()
        estudiante = ttk.Combobox(self.contenido, values=[e.nombre for e in self.sistema.estudiantes])
        estudiante.pack()

        tk.Button(self.contenido, text="Dar de baja",
                  command=lambda: self.sistema.dar_baja(
                      curso.get(), estudiante.get()
                  )).pack(pady=10)

    def vista_info(self):
        self.limpiar()
        tk.Label(self.contenido, text="Listado de cursos", font=("Arial", 16)).pack(pady=10)

        lista = tk.Listbox(self.contenido, width=60)
        lista.pack()

        for c in self.sistema.cursos:
            lista.insert("end", c)
