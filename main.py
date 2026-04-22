import customtkinter as ctk
from ui.app import GestPayApp
from db.conexion import crear_tabla

if __name__ == "__main__":
    # 🔥 Crear base de datos automáticamente
    crear_tabla()

    # 🚀 Iniciar app
    root = ctk.CTk()
    app = GestPayApp(root)
    root.mainloop()