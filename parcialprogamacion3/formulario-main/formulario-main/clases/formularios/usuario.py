class Usuarios:
    def __init__(self):
        self.lista_usuarios = []  
    
    def guardar_usuario(self, nombre, apellido, email, nickname, clave):
        usuario = {
            "nombre": nombre,
            "apellido": apellido,
            "email": email,
            "nickname": nickname,
            "clave": clave
        }
        self.lista_usuarios.append(usuario)  
    
    def obtener_usuario(self):
        return self.lista_usuarios    

    def listar_usuarios(self):
        return str(self.lista_usuarios)