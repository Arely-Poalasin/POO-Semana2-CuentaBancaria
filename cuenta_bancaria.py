# Clase que representa una cuenta bancaria
class CuentaBancaria:
    
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    # Método para depositar dinero
    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo}")
        else:
            print("La cantidad debe ser mayor a 0.")

    # Método para retirar dinero
    def retirar(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo: ${self.saldo}")
        else:
            print("Fondos insuficientes.")

    # Método para mostrar información
    def mostrar_info(self):
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo actual: ${self.saldo}")


# Creación de objetos (cuentas bancarias)
cuenta1 = CuentaBancaria("Arely Poalasin", "001-ABC", 500)
cuenta2 = CuentaBancaria("Carlos López", "002-XYZ", 1000)

# Uso de los métodos
cuenta1.mostrar_info()
cuenta1.depositar(200)
cuenta1.retirar(100)

print("\n-----------------\n")

cuenta2.mostrar_info()
cuenta2.depositar(500)
cuenta2.retirar(300)