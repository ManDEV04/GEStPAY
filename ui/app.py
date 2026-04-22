import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime
import matplotlib.pyplot as plt

from services.gastos_service import *

# 🎨 COLORES PERSONALIZADOS
COLOR_BG = "#1E293B"
COLOR_CARD = "#273549"
COLOR_PRIMARY = "#7C3AED"
COLOR_SUCCESS = "#10B981"
COLOR_DANGER = "#EF4444"
COLOR_INFO = "#0EA5E9"
TEXT_COLOR = "#F8FAFC"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class GestPayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GEStPAY - Gestor de Gastos")
        self.root.geometry("1000x650")

        self.root.configure(fg_color=COLOR_BG)

        self.crear_interfaz()
        self.cargar_gastos()

    def crear_interfaz(self):

        # 🔥 TÍTULO
        titulo = ctk.CTkLabel(
            self.root,
            text="GEStPAY",
            font=("Arial", 30, "bold"),
            text_color=TEXT_COLOR
        )
        titulo.pack(pady=15)

        # 📦 FORMULARIO
        marco_formulario = ctk.CTkFrame(
            self.root,
            corner_radius=15,
            fg_color=COLOR_CARD
        )
        marco_formulario.pack(fill="x", padx=20, pady=10)

        self.entry_fecha = ctk.CTkEntry(marco_formulario, placeholder_text="Fecha (YYYY-MM-DD)")
        self.entry_descripcion = ctk.CTkEntry(marco_formulario, placeholder_text="Descripción")
        self.combo_categoria = ctk.CTkComboBox(
            marco_formulario,
            values=["Comida", "Transporte", "Servicios", "Salud", "Entretenimiento", "Otros"]
        )
        self.entry_monto = ctk.CTkEntry(marco_formulario, placeholder_text="Monto")

        self.entry_fecha.grid(row=0, column=0, padx=10, pady=10)
        self.entry_descripcion.grid(row=0, column=1, padx=10, pady=10)
        self.combo_categoria.grid(row=0, column=2, padx=10, pady=10)
        self.entry_monto.grid(row=0, column=3, padx=10, pady=10)

        self.entry_fecha.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.combo_categoria.set("Comida")

        # 🎯 BOTONES
        marco_botones = ctk.CTkFrame(self.root, fg_color=COLOR_BG)
        marco_botones.pack(pady=10)

        self.btn_agregar = ctk.CTkButton(
            marco_botones,
            text="Agregar",
            fg_color=COLOR_PRIMARY,
            hover_color="#6D28D9",
            corner_radius=12,
            command=self.agregar_gasto
        )
        self.btn_agregar.grid(row=0, column=0, padx=10)

        ctk.CTkButton(
            marco_botones,
            text="Eliminar",
            fg_color=COLOR_DANGER,
            hover_color="#DC2626",
            corner_radius=12,
            command=self.eliminar_gasto
        ).grid(row=0, column=1, padx=10)

        ctk.CTkButton(
            marco_botones,
            text="Editar",
            fg_color=COLOR_SUCCESS,
            hover_color="#059669",
            corner_radius=12,
            command=self.editar_gasto
        ).grid(row=0, column=2, padx=10)

        ctk.CTkButton(
            marco_botones,
            text="Limpiar",
            fg_color="#334155",
            hover_color="#1E293B",
            corner_radius=12,
            command=self.limpiar_campos
        ).grid(row=0, column=3, padx=10)

        ctk.CTkButton(
            marco_botones,
            text="Gráfica",
            fg_color=COLOR_INFO,
            hover_color="#0284C7",
            corner_radius=12,
            command=self.mostrar_grafica
        ).grid(row=0, column=4, padx=10)

        # 📋 TABLA ESTILO OSCURO
        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
                        background="#1E293B",
                        foreground="white",
                        rowheight=25,
                        fieldbackground="#1E293B")

        style.configure("Treeview.Heading",
                        background=COLOR_PRIMARY,
                        foreground="white")

        frame_tabla = ctk.CTkFrame(self.root, fg_color=COLOR_CARD)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)

        columnas = ("id", "fecha", "descripcion", "categoria", "monto")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")

        for col in columnas:
            self.tabla.heading(col, text=col.capitalize())

        self.tabla.pack(fill="both", expand=True)

        # 💰 TOTAL
        self.label_total = ctk.CTkLabel(
            self.root,
            text="Total gastado: $0.00",
            font=("Arial", 18, "bold"),
            text_color=COLOR_SUCCESS
        )
        self.label_total.pack(pady=10)

    # ➕ AGREGAR
    def agregar_gasto(self):
        fecha = self.entry_fecha.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        categoria = self.combo_categoria.get().strip()
        monto = self.entry_monto.get().strip()

        if not fecha or not descripcion or not categoria or not monto:
            messagebox.showwarning("Error", "Completa todos los campos.")
            return

        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            monto = float(monto)
        except:
            messagebox.showerror("Error", "Datos inválidos.")
            return

        insertar_gasto(fecha, descripcion, categoria, monto)

        self.cargar_gastos()
        self.limpiar_campos()

    # 📋 CARGAR (FIX TOTAL)
    def cargar_gastos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        datos = obtener_gastos()

        total = 0
        for fila in datos:
            self.tabla.insert("", "end", values=fila)
            try:
                total += float(fila[4])
            except:
                pass

        self.label_total.configure(text=f"Total gastado: ${total:.2f}")

    # ❌ ELIMINAR
    def eliminar_gasto(self):
        seleccionado = self.tabla.selection()

        if not seleccionado:
            messagebox.showwarning("Error", "Selecciona un gasto.")
            return

        item = self.tabla.item(seleccionado)
        gasto_id = item["values"][0]

        eliminar_gasto(gasto_id)
        self.cargar_gastos()

    # 🧹 LIMPIAR
    def limpiar_campos(self):
        self.entry_fecha.delete(0, "end")
        self.entry_descripcion.delete(0, "end")
        self.entry_monto.delete(0, "end")
        self.combo_categoria.set("Comida")
        self.entry_fecha.insert(0, datetime.now().strftime("%Y-%m-%d"))

        self.btn_agregar.configure(text="Agregar", command=self.agregar_gasto)

    # ✏️ EDITAR
    def editar_gasto(self):
        seleccionado = self.tabla.selection()

        if not seleccionado:
            messagebox.showwarning("Error", "Selecciona un gasto.")
            return

        item = self.tabla.item(seleccionado)
        gasto_id, fecha, descripcion, categoria, monto = item["values"]

        self.entry_fecha.delete(0, "end")
        self.entry_descripcion.delete(0, "end")
        self.entry_monto.delete(0, "end")

        self.entry_fecha.insert(0, fecha)
        self.entry_descripcion.insert(0, descripcion)
        self.combo_categoria.set(categoria)
        self.entry_monto.insert(0, monto)

        def guardar():
            try:
                nuevo_monto = float(self.entry_monto.get())
            except:
                messagebox.showerror("Error", "Monto inválido")
                return

            actualizar_gasto(
                gasto_id,
                self.entry_fecha.get(),
                self.entry_descripcion.get(),
                self.combo_categoria.get(),
                nuevo_monto
            )

            self.cargar_gastos()
            self.limpiar_campos()

        self.btn_agregar.configure(text="Guardar", command=guardar)

    # 📊 GRÁFICA
    def mostrar_grafica(self):
        datos = obtener_gastos_por_categoria()

        if not datos:
            messagebox.showinfo("Sin datos", "No hay datos para graficar.")
            return

        categorias = [d[0] for d in datos]
        montos = [float(d[1]) for d in datos]

        plt.figure()
        plt.pie(montos, labels=categorias, autopct="%1.1f%%")
        plt.title("Gastos por categoría")
        plt.show()