from sistema.usuario import Usuario

class Sistema:
    ID = 0
    def __init__(self, bd):
        self.bd = bd

    def __str__(self):
        return f"Sistema con base de datos: {self.bd}"
    
    def login(self, usuario, contraseña):
        if usuario in self.bd:
            usuario_objeto = self.bd[usuario]
            
            if usuario_objeto.validar_password(contraseña):
                return f"Login exitoso para el usuario: {usuario}"
            else:
                return "Usuario o contraseña incorrectos."
        else:
            return "Usuario o contraseña incorrectos."
        
    def register(self, nuevo_usuario):
        if nuevo_usuario in self.bd:
            return "El usuario ya existe. Intente con otro nombre."
        else:
             Sistema.ID += 1
             nuevo_usuario.id = Sistema.ID
            
             self.bd[nuevo_usuario.username] = nuevo_usuario 
            
             return f"Usuario {nuevo_usuario.name} registrado exitosamente con ID {nuevo_usuario.id}."


    def mostrar_registros():
        if not bd:
            print("No hay usuarios registrados.")
        else:
            for usuario, contraseña in bd.items():
                print(f"Usuario: {usuario}, Contraseña: {contraseña}")     
        
        
        

    

