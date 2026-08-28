


class Sandwich:
    def __init__(self, nombre:str, precio:int, ingredientes:str, esCombo:bool):
        self.nombre = nombre
        self.precio = precio
        self.ingredientes = ingredientes
        self.esCombo = esCombo


    def obtenerPrecioFinal(self):
        if self.esCombo:
            return self.precio + 2000
        return self.precio

    def obtenerDescripcion(self):
        combo_text = "Combo" if self.esCombo else "Individual"
        return f"{self.nombre} ({combo_text}): ${self.obtenerPrecioFinal():.0f} - Ingredientes: {self.ingredientes}"
    