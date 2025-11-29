class Usuario:
    def __init__(self, username, password, name, email, id=None):
        self.id = id
        self.username = username
        self.password = password
        self.name = name
        self.email = email
        self.saldo = 0.0
        self.productos_comprados = []

    def __str__(self):
        return f"Usuario {self.username}, {self.name}, {self.email} fue creado con éxito."

    def validar_password(self, password):
        return self.password == password
    
    def actualizar_email(self, new_email):
        self.email = new_email
        return f"Email actualizado a: {self.email}"
    
    def agregar_saldo(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Se agregaron ${cantidad:.2f}. Saldo actual: ${self.saldo:.2f}")
        else:
            print("La cantidad a agregar debe ser positiva.")

    def mostrar_saldo(self):
        print(f"Saldo disponible de {self.name}: ${self.saldo:.2f}")

    def comprar(self, producto, precio):
        if self.saldo >= precio:
            self.saldo -= precio
            self.productos_comprados.append((producto, precio))
            
            print(f"Compra exitosa: {producto} (${precio:.2f}).")
            self.mostrar_saldo()
        else:
            falta = precio - self.saldo
            print(f"¡Saldo insuficiente! Necesitas ${precio:.2f} pero solo tienes ${self.saldo:.2f}.")
            print(f"Te faltan ${falta:.2f} para completar la compra.")

    def mostrar_compras(self):
        if not self.productos_comprados:
            print(f"{self.name} no ha realizado ninguna compra todavía.")
            return

        print(f"Historial de compras de {self.name}:")
        for i, (producto, precio) in enumerate(self.productos_comprados, 1):
            print(f"   {i}. {producto} - ${precio:.2f}")