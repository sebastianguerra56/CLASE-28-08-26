from sandwich import Sandwich

class SandwichCarne(Sandwich):
    def __init__(self, nombre:str, precio:int, ingredientes:str, tipo_carne:str, esCombo:bool):
        super().__init__(nombre, precio, ingredientes, esCombo)
        self.tipo_carne = tipo_carne

    def obtenerDescripcion(self):
        base_description = super().obtenerDescripcion()
        return f"{base_description} - Tipo de Carne: {self.tipo_carne}"

    def obtenerAcompañamientos(self):
        if self.tipo_carne.lower() == "churrasco":
            return "Empanadas"
        elif self.tipo_carne.lower() == "hamburguesa":
            return "Papas fritas"
        return "Aros de cebolla"
    