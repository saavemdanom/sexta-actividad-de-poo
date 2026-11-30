"""Actividad 6 - Agenda de contactos con CRUD sobre un archivo de texto (Tkinter)."""
import os
import re
import tkinter as tk
from tkinter import ttk, messagebox

ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contactos.txt")
SEPARADOR = ";"
PATRON_CORREO = re.compile(r"^[^@\s;]+@[^@\s;]+\.[^@\s;]+$")
PATRON_TELEFONO = re.compile(r"^\+?[0-9 ]{7,15}$")


# ----------------------------- MODELO ---------------------------------
class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def a_linea(self):
        return SEPARADOR.join((self.nombre, self.telefono, self.correo))

    @staticmethod
    def desde_linea(linea):
        partes = linea.rstrip("\n").split(SEPARADOR)
        if len(partes) != 3:
            return None
        return Contacto(*partes)

    def validar(self):
        """Lanza ValueError con un mensaje claro si algún dato es inválido."""
        if not self.nombre:
            raise ValueError("El nombre es obligatorio.")
        if SEPARADOR in self.nombre:
            raise ValueError(f"El nombre no puede contener «{SEPARADOR}».")
        if not PATRON_TELEFONO.match(self.telefono):
            raise ValueError("El teléfono debe tener entre 7 y 15 dígitos (puede iniciar con +).")
        if not PATRON_CORREO.match(self.correo):
            raise ValueError("El correo no tiene un formato válido (ejemplo: nombre@correo.com).")


class RepositorioContactos:
    """Operaciones CRUD sobre el archivo de texto (un contacto por línea)."""

    def __init__(self, ruta=ARCHIVO):
        self.ruta = ruta
        if not os.path.exists(ruta):
            open(ruta, "w", encoding="utf-8").close()

    def leer_todos(self):                                   # READ
        with open(self.ruta, encoding="utf-8") as f:
            contactos = [Contacto.desde_linea(l) for l in f if l.strip()]
        return [c for c in contactos if c is not None]

    def buscar(self, texto):                                # READ filtrado
        texto = texto.lower()
        return [c for c in self.leer_todos()
                if texto in c.nombre.lower() or texto in c.telefono or texto in c.correo.lower()]

    def _existe(self, nombre, contactos):
        return any(c.nombre.lower() == nombre.lower() for c in contactos)

    def _guardar(self, contactos):
        with open(self.ruta, "w", encoding="utf-8") as f:
            for c in contactos:
                f.write(c.a_linea() + "\n")

    def crear(self, contacto):                              # CREATE
        contacto.validar()
        contactos = self.leer_todos()
        if self._existe(contacto.nombre, contactos):
            raise ValueError(f"Ya existe un contacto llamado «{contacto.nombre}».")
        with open(self.ruta, "a", encoding="utf-8") as f:
            f.write(contacto.a_linea() + "\n")

    def actualizar(self, nombre_original, nuevo):           # UPDATE
        nuevo.validar()
        contactos = self.leer_todos()
        indice = next((i for i, c in enumerate(contactos)
                       if c.nombre.lower() == nombre_original.lower()), None)
        if indice is None:
            raise ValueError(f"No existe el contacto «{nombre_original}».")
        otros = contactos[:indice] + contactos[indice + 1:]
        if self._existe(nuevo.nombre, otros):
            raise ValueError(f"Ya existe otro contacto llamado «{nuevo.nombre}».")
        contactos[indice] = nuevo
        self._guardar(contactos)

    def eliminar(self, nombre):                             # DELETE
        contactos = self.leer_todos()
        restantes = [c for c in contactos if c.nombre.lower() != nombre.lower()]
        if len(restantes) == len(contactos):
            raise ValueError(f"No existe el contacto «{nombre}».")
        self._guardar(restantes)


# ------------------------------ VISTA ---------------------------------
class VentanaAgenda(tk.Tk):
    def __init__(self, repositorio=None):
        super().__init__()
        self.repo = repositorio or RepositorioContactos()
        self.title("Agenda de contactos - CRUD")
        self.geometry("640x470")
        self.minsize(600, 440)

        self.nombre, self.telefono, self.correo = tk.StringVar(), tk.StringVar(), tk.StringVar()
        self.seleccionado = None  # nombre original del contacto elegido en la tabla

        # Formulario (norte)
        form = ttk.LabelFrame(self, text="Datos del contacto", padding=12)
        form.pack(fill="x", padx=12, pady=(12, 6))
        for fila, (txt, var) in enumerate((("Nombre:", self.nombre), ("Teléfono:", self.telefono),
                                           ("Correo:", self.correo))):
            ttk.Label(form, text=txt).grid(row=fila, column=0, sticky="w", pady=3)
            ttk.Entry(form, textvariable=var, width=40).grid(row=fila, column=1, sticky="we", padx=8)
        form.columnconfigure(1, weight=1)

        # Botones CRUD
        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=12, pady=6)
        for texto, cmd in (("Create (Crear)", self.crear), ("Read (Leer)", self.leer),
                           ("Update (Actualizar)", self.actualizar), ("Delete (Eliminar)", self.eliminar),
                           ("Limpiar", self.limpiar)):
            ttk.Button(botones, text=texto, command=cmd).pack(side="left", expand=True, fill="x", padx=3)

        # Tabla (centro)
        self.tabla = ttk.Treeview(self, columns=("nombre", "telefono", "correo"), show="headings", height=9)
        for col, txt, ancho in (("nombre", "Nombre", 180), ("telefono", "Teléfono", 130), ("correo", "Correo", 240)):
            self.tabla.heading(col, text=txt)
            self.tabla.column(col, width=ancho)
        self.tabla.pack(fill="both", expand=True, padx=12, pady=(6, 4))
        self.tabla.bind("<<TreeviewSelect>>", self.al_seleccionar)

        self.estado = ttk.Label(self, text="", anchor="w")
        self.estado.pack(fill="x", padx=12, pady=(0, 8))
        self.mostrar(self.repo.leer_todos())

    # --- utilidades
    def _contacto_formulario(self):
        return Contacto(self.nombre.get().strip(), self.telefono.get().strip(), self.correo.get().strip())

    def mostrar(self, contactos, mensaje=None):
        self.tabla.delete(*self.tabla.get_children())
        for c in contactos:
            self.tabla.insert("", tk.END, values=(c.nombre, c.telefono, c.correo))
        self.estado.config(text=mensaje or f"{len(contactos)} contacto(s) mostrados.")

    def limpiar(self):
        for v in (self.nombre, self.telefono, self.correo):
            v.set("")
        self.seleccionado = None
        self.tabla.selection_remove(self.tabla.selection())

    def al_seleccionar(self, _evento=None):
        sel = self.tabla.selection()
        if sel:
            n, t, c = self.tabla.item(sel[0], "values")
            self.nombre.set(n)
            self.telefono.set(str(t))
            self.correo.set(c)
            self.seleccionado = n

    # --- botones CRUD
    def crear(self):
        try:
            self.repo.crear(self._contacto_formulario())
        except ValueError as err:
            messagebox.showerror("No se pudo crear", str(err))
            return
        messagebox.showinfo("Contacto creado", "El contacto se guardó en el archivo.")
        self.limpiar()
        self.mostrar(self.repo.leer_todos())

    def leer(self):
        filtro = self.nombre.get().strip()
        if filtro:
            resultado = self.repo.buscar(filtro)
            self.mostrar(resultado, f"{len(resultado)} resultado(s) para «{filtro}».")
            if not resultado:
                messagebox.showinfo("Sin resultados", f"No se encontraron contactos con «{filtro}».")
        else:
            self.mostrar(self.repo.leer_todos())

    def actualizar(self):
        if self.seleccionado is None:
            messagebox.showwarning("Seleccione un contacto", "Primero seleccione en la tabla el contacto a actualizar.")
            return
        try:
            self.repo.actualizar(self.seleccionado, self._contacto_formulario())
        except ValueError as err:
            messagebox.showerror("No se pudo actualizar", str(err))
            return
        messagebox.showinfo("Contacto actualizado", "Los cambios se guardaron en el archivo.")
        self.limpiar()
        self.mostrar(self.repo.leer_todos())

    def eliminar(self):
        if self.seleccionado is None:
            messagebox.showwarning("Seleccione un contacto", "Primero seleccione en la tabla el contacto a eliminar.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar a «{self.seleccionado}»?"):
            return
        try:
            self.repo.eliminar(self.seleccionado)
        except ValueError as err:
            messagebox.showerror("No se pudo eliminar", str(err))
            return
        self.limpiar()
        self.mostrar(self.repo.leer_todos(), "Contacto eliminado.")


if __name__ == "__main__":
    VentanaAgenda().mainloop()
