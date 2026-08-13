from pathlib import Path
import sys
import tkinter as tk
from tkinter import ttk, messagebox

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from services.user_service import UserService


class AppWindow(tk.Tk):

    def __init__(self, service: UserService):
        super().__init__()
        self.service = service

        self.title("Registro de Usuarios")
        self.geometry("1100x700")
        self.configure(bg="#EAF2F8")

        self.crear_interfaz()

    def crear_interfaz(self):

        # Título
        tk.Label(
            self, text="REGISTRO DE USUARIOS",
            bg="#1E3A5F", fg="white",
            font=("Arial", 22, "bold")
        ).grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 20))

        # Campos
        campos = [
            ("Nombre", "entry_fname"),
            ("Apellido", "entry_lname"),
            ("Edad", "entry_age"),
            ("Correo", "entry_email"),
            ("Teléfono", "entry_telefono"),
            ("Carrera", "entry_carrera")
        ]

        for i, (texto, nombre) in enumerate(campos):
            fila = i // 2 + 1
            columna = (i % 2) * 2

            tk.Label(
                self, text=texto,
                bg="#EAF2F8", fg="#1E3A5F",
                font=("Arial", 10, "bold")
            ).grid(row=fila, column=columna, padx=15, pady=10, sticky="e")

            entrada = tk.Entry(self, width=25)
            entrada.grid(row=fila, column=columna + 1, padx=15, pady=10)

            setattr(self, nombre, entrada)

        # Botones
        tk.Button(
            self, text="Registrar Usuario",
            command=self.create_new_user,
            bg="#2563EB", fg="white",
            font=("Arial", 10, "bold")
        ).grid(row=4, column=1, padx=10, pady=20)

        tk.Button(
            self, text="Eliminar Usuario",
            command=self.delete_user,
            bg="#DC2626", fg="white",
            font=("Arial", 10, "bold")
        ).grid(row=4, column=2, padx=10, pady=20)

        # Tabla
        self.tree = ttk.Treeview(
            self,
            columns=("fname", "lname", "age", "email", "telefono", "carrera"),
            show="headings"
        )

        nombres = ["Nombre", "Apellido", "Edad", "Correo", "Teléfono", "Carrera"]

        for columna, nombre in zip(
            ("fname", "lname", "age", "email", "telefono", "carrera"),
            nombres
        ):
            self.tree.heading(columna, text=nombre)
            self.tree.column(columna, anchor="center", width=150)

        self.tree.grid(
            row=5, column=0, columnspan=4,
            padx=25, pady=20, sticky="nsew"
        )

        self.rowconfigure(5, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)
        self.columnconfigure(3, weight=1)

        self.render_data_table()

    def clear_entries(self):
        for entrada in (
            self.entry_fname,
            self.entry_lname,
            self.entry_age,
            self.entry_email,
            self.entry_telefono,
            self.entry_carrera
        ):
            entrada.delete(0, "end")

        self.entry_fname.focus()

    def create_new_user(self):

        self.service.create_one(
            self.entry_fname.get(),
            self.entry_lname.get(),
            self.entry_age.get(),
            self.entry_email.get(),
            self.entry_telefono.get(),
            self.entry_carrera.get()
        )

        self.render_data_table()
        self.clear_entries()

    def delete_user(self):

        seleccionado = self.tree.selection()

        if seleccionado:
            indice = self.tree.index(seleccionado[0])
            self.service.delete_one(indice)
            self.render_data_table()
        else:
            messagebox.showwarning(
                "Aviso",
                "Selecciona un usuario."
            )

    def render_data_table(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for user in self.service.find_all():
            self.tree.insert(
                "",
                "end",
                values=(
                    user.fname,
                    user.lname,
                    user.age,
                    user.email,
                    user.telefono,
                    user.carrera
                )
            )