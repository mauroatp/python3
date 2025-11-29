from sistema.clase_sistema import Sistema
from sistema.usuario import Usuario

def main():
    db = {}
    sistema = Sistema(db)

    print("\n--- Registro de Usuario ---")
    Usuario1 = Usuario("pedro1", "1234", "Pedro", "pedro@gmail.com")
    sistema.register(Usuario1)
    print(Usuario1)

    print("\n--- Login Correcto ---")
    print(sistema.login(Usuario1.username, Usuario1.password))

    print("\n--- Actualización de Email ---")
    print(Usuario1.actualizar_email("pedro2@gmail.com"))
    print(Usuario1)

    print("\n--- Login con Contraseña Incorrecta ---")
    print(sistema.login("pedro1", "contraseña_incorrecta"))

    print("\n--- Registro de Usuario Existente ---")
    UsuarioError = Usuario("pedro1", "1234", "Pedro", "pedro@gmail.com")
    print(sistema.register(UsuarioError))
    
    print("\n--- Registro de Usuario y gestión de Saldo y Compras ---")
    usuario2 = Usuario("jose", "12345", "Jose", "jose@gmail.com")
    print(sistema.register(Usuario1))
    print(usuario2.mostrar_saldo())

    print("\n--- Agregar Saldo ---")
    usuario2.agregar_saldo(500.00)
    usuario2.agregar_saldo(25.50)

    print("\n--- Compras ---")
    usuario2.comprar("Licuadora Profesional", 300.00)
    usuario2.comprar("Tostadora Vintage", 150.75)

    print("\n--- Mostrar Compras ---")
    print(usuario2.mostrar_compras())

    print("\n--- Compra con Saldo Insuficiente ---")
    usuario2.comprar("Cafetera Automática", 100.00)


if __name__ == '__main__':
    main()