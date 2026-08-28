from pedido import Pedido
from sandwich_pollo import SandwichPollo
from sandwich_carne import SandwichCarne
from sandwich_vegetariano import SandwichVegetariano


def main():

    # Crear sandwiches
    sandwich1 = SandwichPollo("Pollo BBQ", 5000, "Pollo, lechuga, tomate, salsa BBQ", "Crispy",True)
    sandwich2 = SandwichCarne("Carne Asada", 6000, "Carne, cebolla, pimientos, queso", "Hamburguesa", False)
    sandwich3 = SandwichVegetariano("Veggie Delight", 7000, "Lechuga, tomate, pepino, hummus", True)


    # Crear un pedido
    pedido1 = Pedido(1)

    # Agregar sandwiches al pedido
    pedido1.agregarSandwich(sandwich1)
    pedido1.agregarSandwich(sandwich2)
    pedido1.agregarSandwich(sandwich3)

    # Obtener descripción del pedido
    detalle_pedido = pedido1.obtenerDetalle()
    print(detalle_pedido)





if __name__ == "__main__":
    main()