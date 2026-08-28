from sandwich import Sandwich

class SandwichPollo(Sandwich):
    def __init__(self, nombre:str, precio:int, ingredientes:str, tipo_pollo:str, esCombo:bool):
        super().__init__(nombre, precio, ingredientes, esCombo)
        self.tipo_pollo = tipo_pollo

    def obtenerDescripcion(self):
        base_description = super().obtenerDescripcion()
        return f"{base_description} - Tipo de Pollo: {self.tipo_pollo}"

    def obtenerSalsa(self):
        if self.tipo_pollo.lower() == "crispy":
            return "Salsa BBQ"
        elif self.tipo_pollo.lower() == "grillado":
            return "Salsa de ajo"
        return "Ketchup"