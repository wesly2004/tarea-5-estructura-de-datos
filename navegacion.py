# -----------------------------------------------------------
#                 CLASE NAVEGADOR (PILA)
# -----------------------------------------------------------
# Esta clase simula el historial de navegación de un navegador web.
# Utiliza una estructura de datos tipo PILA (LIFO: Last In, First Out).
# Las operaciones principales son:
# - PUSH  -> visitar_pagina()
# - POP   -> regresar()
# -----------------------------------------------------------

class Navegador:
    def __init__(self):
        # La pila donde se guardará el historial de páginas
        self.historial = []

    def visitar_pagina(self, pagina):
        # Agrega una página al tope de la pila (PUSH)
        self.historial.append(pagina)
        print(f" Visitaste: {pagina}")

    def regresar(self):
        # Permite volver a la página anterior (POP)
        if len(self.historial) > 1:
            pagina_actual = self.historial.pop()  # Saca la última página visitada
            print(f"Regresaste desde: {pagina_actual}")
            print(f" Ahora estás en: {self.historial[-1]}")
        else:
            print("⚠ No puedes regresar. Solo hay una página en el historial.")

    def mostrar_historial(self):
        # Muestra el contenido de la pila (del más reciente al más antiguo)
        print("\n Historial de navegación:")
        if not self.historial:
            print("   (Vacío)")
        else:
            for pag in reversed(self.historial):
                print(f"- {pag}")


# -----------------------------------------------------------
#           DEMOSTRACIÓN DEL FUNCIONAMIENTO DE LA PILA
# -----------------------------------------------------------

print("=== SIMULACIÓN DE PILA (Navegador Web) ===")
nav = Navegador()

# Visitando páginas (PUSH)
nav.visitar_pagina("google.com")
nav.visitar_pagina("youtube.com")
nav.visitar_pagina("facebook.com")

# Mostrar historial
nav.mostrar_historial()

# Regresar páginas (POP)
nav.regresar()
nav.regresar()
