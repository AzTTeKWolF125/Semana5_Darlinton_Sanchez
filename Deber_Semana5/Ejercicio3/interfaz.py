import tkinter as tk
from tkinter import ttk, messagebox
from logica import SistemaTareas

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Tareas")
        self.root.geometry("900x500")
        self.root.configure(bg="#1e1e1e")

        self.sistema = SistemaTareas()

        self.menu = tk.Frame(root, bg="#2c2c2c", width=200)
        self.menu.pack(side="left", fill="y")

        self.contenido = tk.Frame(root, bg="#1e1e1e")
        self.contenido.pack(side="right", expand=True, fill="both")

        opciones = [
            ("Crear Equipo", self.vista_equipo),
            ("Agregar Miembro", self.vista_miembro),
            ("Crear Tarea", self.vista_tarea),
            ("Asignar Tarea", self.vista_asignar),
            ("Ver Información", self.vista_listar)
        ]

        for texto, comando in opciones:
            tk.Button(
                self.menu, text=texto, command=comando,
                bg="#333", fg="white", relief="flat", height=2
            ).pack(fill="x", pady=5, padx=10)

        self.vista_equipo()

    def limpiar(self):
        for w in self.contenido.winfo_children():
            w.destroy()

    # ---------- VISTAS ----------
    def vista_equipo(self):
        self.limpiar()

        tk.Label(self.contenido, text="Crear Equipo",
                 fg="white", bg="#1e1e1e", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Nombre del equipo",
                 fg="white", bg="#1e1e1e").pack()

        nombre = tk.Entry(self.contenido)
        nombre.pack()

        def crear():
            self.sistema.crear_equipo(nombre.get())
            messagebox.showinfo("OK", "Equipo creado")

        tk.Button(self.contenido, text="Crear Equipo",
                  command=crear, bg="#4caf50", fg="white").pack(pady=10)

    def vista_miembro(self):
        self.limpiar()

        tk.Label(self.contenido, text="Agregar Miembro",
                 fg="white", bg="#1e1e1e", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Equipo",
                 fg="white", bg="#1e1e1e").pack()

        equipo = ttk.Combobox(self.contenido,
                              values=[e.nombre for e in self.sistema.equipos])
        equipo.pack()

        tk.Label(self.contenido, text="Nombre",
                 fg="white", bg="#1e1e1e").pack()

        nombre = tk.Entry(self.contenido)
        nombre.pack()

        tk.Label(self.contenido, text="Apellido",
                 fg="white", bg="#1e1e1e").pack()

        apellido = tk.Entry(self.contenido)
        apellido.pack()

        tk.Label(self.contenido, text="ID del miembro",
                 fg="white", bg="#1e1e1e").pack()

        id_m = tk.Entry(self.contenido)
        id_m.pack()

        def agregar():
            nombre_completo = f"{nombre.get()} {apellido.get()}"
            self.sistema.agregar_miembro(equipo.get(), nombre_completo, id_m.get())
            messagebox.showinfo("OK", "Miembro agregado")

        tk.Button(self.contenido, text="Agregar Miembro",
                  command=agregar, bg="#2196f3", fg="white").pack(pady=10)

    def vista_tarea(self):
        self.limpiar()

        tk.Label(self.contenido, text="Crear Tarea",
                 fg="white", bg="#1e1e1e", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Equipo",
                 fg="white", bg="#1e1e1e").pack()

        equipo = ttk.Combobox(self.contenido,
                              values=[e.nombre for e in self.sistema.equipos])
        equipo.pack()

        tk.Label(self.contenido, text="Título de la tarea",
                 fg="white", bg="#1e1e1e").pack()

        titulo = tk.Entry(self.contenido)
        titulo.pack()

        tk.Label(self.contenido, text="Descripción",
                 fg="white", bg="#1e1e1e").pack()

        descripcion = tk.Entry(self.contenido)
        descripcion.pack()

        def crear():
            self.sistema.crear_tarea(equipo.get(), titulo.get(), descripcion.get())
            messagebox.showinfo("OK", "Tarea creada")

        tk.Button(self.contenido, text="Crear Tarea",
                  command=crear, bg="#4caf50", fg="white").pack(pady=10)

    def vista_asignar(self):
        self.limpiar()

        tk.Label(self.contenido, text="Asignar Tarea",
                 fg="white", bg="#1e1e1e", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.contenido, text="Equipo",
                 fg="white", bg="#1e1e1e").pack()

        equipo = ttk.Combobox(self.contenido,
                              values=[e.nombre for e in self.sistema.equipos])
        equipo.pack()

        tk.Label(self.contenido, text="Tarea",
                 fg="white", bg="#1e1e1e").pack()

        tarea = ttk.Combobox(self.contenido)
        tarea.pack()

        tk.Label(self.contenido, text="Miembro",
                 fg="white", bg="#1e1e1e").pack()

        miembro = ttk.Combobox(self.contenido)
        miembro.pack()

        def cargar(event):
            eq = self.sistema.obtener_equipo(equipo.get())
            if eq:
                tarea["values"] = [t.titulo for t in eq.tareas]
                miembro["values"] = [m.nombre for m in eq.miembros]

        equipo.bind("<<ComboboxSelected>>", cargar)

        def asignar():
            self.sistema.asignar_tarea(equipo.get(), tarea.get(), miembro.get())
            messagebox.showinfo("OK", "Tarea asignada")

        tk.Button(self.contenido, text="Asignar Tarea",
                  command=asignar, bg="#ff9800", fg="white").pack(pady=10)

    def vista_listar(self):
        self.limpiar()

        tk.Label(self.contenido, text="Información del Sistema",
                 fg="white", bg="#1e1e1e", font=("Arial", 16)).pack(pady=10)

        lista = tk.Listbox(self.contenido, width=70)
        lista.pack(pady=10)

        for e in self.sistema.equipos:
            lista.insert("end", f"Equipo: {e.nombre}")
            for t in e.tareas:
                asignado = t.miembro.nombre if t.miembro else "Sin asignar"
                lista.insert("end", f"  - {t.titulo} → {asignado}")
