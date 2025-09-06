from usuario import Usuarios
def abrir_ventana_registro(usuarios):
    import tkinter as tk
    ventana = tk.Toplevel()
    ventana.title("Usuario")
    ventana.geometry("600x400")
    ventana.resizable(False, False)


    titulo = tk.Label(ventana, text="Formulario", font=("Arial", 20))
    titulo.place(x=260, y=10)
    tk.Label(ventana, text="Usuario:").place(x=20, y=60)
    txtnombre = tk.Entry(ventana)
    txtnombre.place(x=95, y=68)
    tk.Label(ventana,  text="Usuario:").place(x=20, y=60)
    txtapellido = tk.Entry(ventana) 

    tk.Label(ventana,  text="email:").place(x=20, y=85)
    txtemail = tk.Entry(ventana) 
    txtemail.place(x=95, y=88)
    tk.Label(ventana, text="Nickname:").place(x=20, y=110)
    txtnickname = tk.Entry(ventana)
    txtnickname.place(x=95, y=110)
    tk.Label(ventana, text="Clave:").place(x=20, y=128)
    txtclave = tk.Entry(ventana, show="*")  
    txtclave.place(x=95, y=130)

    lista_usuarios_text = tk.StringVar()
    mensaje_label = tk.Label(ventana, text="", fg="green")
    mensaje_label.place(x=80, y=250)
    lista_usuarios_label = tk.Label(ventana, textvariable=lista_usuarios_text, justify="left", relief="sunken", width=50, height=10)
    lista_usuarios_label.place(x=80, y=280)

    def guardar_usuario():
        nombre = txtnombre.get()
        apellido = txtapellido.get()
        email = txtemail.get()
        apodo = txtnickname.get()
        clave = txtclave.get()
        usuarios.guardar_usuario(nombre, apellido, email, apodo, clave)
        mensaje_label.config(text="Usuario guardado correctamente")
    
    def listar_usuarios():
        lista = usuarios.obtener_usuario()  
        lista_texto = ""
        for u in lista:
            lista_texto += u["nombre"] + " (" + u["nickname"] + ")\n"
        lista_usuarios_text.set(lista_texto.strip())

    guardar_btn = tk.Button(ventana, text="Guardar", command=guardar_usuario)
    guardar_btn.place(x=290, y=200)
    lista_btn = tk.Button(ventana, text="Lista Usuarios", command=listar_usuarios)
    lista_btn.place(x=160, y=200)
    