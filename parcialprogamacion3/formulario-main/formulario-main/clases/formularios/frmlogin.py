from usuario import Usuarios
import tkinter as tk
import frmreguser as frmreguser
from FrmDashboard import FrmDashboard
from tkinter import messagebox

ventana = tk.Tk()
ventana.title("LOGIN")
ventana.geometry("600x400")
ventana.resizable(True, False)

usuarios = Usuarios() 

titulo = tk.Label(ventana, text="LOGIN", font=("Arial", 20))
titulo.place(x=260, y=10)
tk.Label(ventana, text="nickname:").place(x=27, y=65)
txtnombre = tk.Entry(ventana)
txtnombre.place(x=95, y=68)
tk.Label(ventana, text="Clave:").place(x=50, y=97)
txtclave = tk.Entry(ventana, show="*")  
txtclave.place(x=95, y=97)

def validar_usuario():
    nickname = txtnombre.get()
    clave = txtclave.get()
    usuario_encontrado = None
    for usuario in usuarios.obtener_usuario():
        if usuario["nickname"] == nickname and usuario["clave"] == clave:
            usuario_encontrado = usuario
            break
    if usuario_encontrado:
        FrmDashboard(usuario_encontrado["nombre"], usuario_encontrado["apellido"])
    else:
        messagebox.showerror("Error", "Usuario o clave incorrectos")

guardar_btn = tk.Button(ventana, text="Validar", command=validar_usuario)
guardar_btn.place(x=290, y=200)


def abrir_registro():
    frmreguser.abrir_ventana_registro(usuarios)

btn_registrar = tk.Button(ventana, text="Registrar usuario", command=abrir_registro)
btn_registrar.place(x=250, y=250)
ventana.mainloop()