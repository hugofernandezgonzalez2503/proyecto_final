from estacion import Estacion
from plato import Plato


class Mostrador(Estacion):
    """Representa el mostrador de entrega de la zona superior de la cocina.

    Permite a la Chef 1 entregar un plato lleno para completar un pedido activo
    o contabilizar un fallo si no coincide con ningún pedido en espera.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa el mostrador de entrega con su posición y sprite."""
        super().__init__(x, y, imagen)

    def interactuar(self, chef, tablero=None) -> bool:
        """Gestiona la entrega de un plato lleno en el mostrador.

        :param chef: objeto de la clase Chef que realiza la entrega
        :param tablero: objeto Tablero que gestiona los pedidos, puntos y fallos
        :return: True si se entregó un plato, False en caso contrario
        """
        if not isinstance(chef.plato, Plato) or chef.plato.esta_vacio():
            return False

        receta_entregada=chef.plato.receta_terminada
        # El plato desaparece al entregarse en el mostrador
        chef.plato=None

        if tablero is not None:
            tablero.entregar_pedido(receta_entregada)

        return True