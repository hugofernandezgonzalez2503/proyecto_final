from estacion import Estacion
from plato import Plato


class CuboBasura(Estacion):
    """Representa el cubo de basura compartido de la cocina.

    Permite a ambos chefs vaciar el contenido de un plato que lleven en la mano
    sin destruir el plato ni sumar fallos.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa el cubo de basura con su posición y sprite."""
        super().__init__(x, y, imagen)

    def interactuar(self, chef) -> bool:
        """Vacía el plato del chef si lleva comida, manteniendo el plato en su mano.

        :param chef: objeto de la clase Chef que realiza la acción
        :return: True si se vació el plato, False en caso contrario
        """
        if isinstance(chef.plato, Plato) and not chef.plato.esta_vacio():
            chef.plato.vaciar()
            return True

        return False