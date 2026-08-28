from sandwich import Sandwich

class SandwichVegetariano(Sandwich):
    def __init__(self, nombre:str, precio:int, ingredientes:str, esCombo:bool):
        super().__init__(nombre, precio, ingredientes, esCombo)
        self.tipo = "Vegetariano"

    def obtenerDescripcion(self):
        base_description = super().obtenerDescripcion()
        return f"{base_description} - Tipo: {self.tipo}"

    def obtenerTipoPan(self):
        return "Pan integral"

    def esAptoParaVeganos(self):
        return True
    