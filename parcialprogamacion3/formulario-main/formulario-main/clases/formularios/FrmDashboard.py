import tkinter as tk

class FrmDashboard:
    def __init__(self, nombre, apellido):
        self.ventana = tk.Toplevel()
        self.ventana.title("Dashboard")
        self.ventana.geometry("400x300")
        self.ventana.resizable(False, False)

        mensaje = f"Bienvenido, {nombre} {apellido}!"
        tk.Label(self.ventana, text=mensaje, font=("Arial", 16)).pack(pady=20)

        self.imagen = tk.PhotoImage(file="default_user.png")
        tk.Label(self.ventana, image=self.imagen).pack(pady=10)
