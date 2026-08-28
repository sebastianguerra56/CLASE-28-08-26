from sandwich import Sandwich

class Pedido:
    def __init__(self, numero:int):
        self.numero = numero
        self.sandwiches = []

    def agregarSandwich(self, sandwich: Sandwich):
        self.sandwiches.append(sandwich)

    def calcularTotal(self):
        total = sum(sandwich.obtenerPrecioFinal() for sandwich in self.sandwiches)
        return total

    def obtenerDetalle(self):
        detalle = "Descripción del pedido:\n"
        for sandwich in self.sandwiches:
            detalle += f"{sandwich.obtenerDescripcion()}\n"
        detalle += f"Total: ${self.calcularTotal():.0f}"
        return detalle