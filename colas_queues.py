
#   CLASE BANCO (COLA)
# Esta clase simula la atención de clientes en un banco.
# Utiliza una estructura de datos tipo COLA (FIFO: First In, First Out).
# Las operaciones principales son:
class Banco:
    def __init__(self):
        # Lista usada como cola donde los clientes esperan su turno
        self.cola_clientes = []

    def agregar_cliente(self, nombre):
        # Inserta un cliente al final de la cola (ENQUEUE)
        self.cola_clientes.append(nombre)
        print(f" Cliente agregado a la fila: {nombre}")

    def atender_cliente(self):
        # Atiende al primer cliente en llegar (DEQUEUE)
        if self.cola_clientes:
            cliente_atendido = self.cola_clientes.pop(0)
            print(f" Atendiendo ahora a: {cliente_atendido}")
        else:
            print(" No hay clientes para atender.")

    def mostrar_cola(self):
        # Muestra los clientes que están esperando su turno
        print("\n Clientes en espera:")
        if not self.cola_clientes:
            print("   No hay clientes.")
        else:
            for cli in self.cola_clientes:
                print(f"- {cli}")


# -----------------------------------------------------------
#       DEMOSTRACIÓN DEL FUNCIONAMIENTO DE LA COLA
# -----------------------------------------------------------

print("\n\n=== SIMULACIÓN DE COLA (Banco) ===")
banco = Banco()

# Agregando clientes (ENQUEUE)
banco.agregar_cliente("Juan")
banco.agregar_cliente("María")
banco.agregar_cliente("Pedro")

# Mostrar cola
banco.mostrar_cola()

# Atender clientes (DEQUEUE)
banco.atender_cliente()
banco.atender_cliente()

# Mostrar cola restante
banco.mostrar_cola()
