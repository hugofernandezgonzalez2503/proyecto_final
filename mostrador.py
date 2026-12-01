from estacion import Estacion
from plato import Plato


class Mostrador(Estacion):
    """Representa el mostrador de entrega de la zona superior de la cocina.

    Permite entregar un plato lleno para completar un pedido activo o
    contabilizar un fallo si el plato no coincide con ningún pedido en espera.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa el mostrador de entrega con su posición y sprite.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite del mostrador
        """
        super().__init__(x, y, imagen)

    def interactuar(self, chef, tablero=None) -> bool:
        """Gestiona la entrega de un plato lleno en el mostrador.

        Reglas del juego:
        - Si el chef tiene las manos vacías o lleva un plato vacío, no hace nada.
        - Si lleva un plato lleno, el plato desaparece (chef.plato = None):
          * Si coincide con un pedido en espera del tablero, se completa y suma puntos.
          * Si no coincide con ningún pedido (o no es una receta válida), suma un fallo.

        :param chef: objeto de la clase Chef que realiza la entrega
        :param tablero: objeto Tablero que gestiona los pedidos, puntos y fallos
        :return: True si se entregó un plato, False en caso contrario
        """
        # Solo se puede entregar si el chef lleva un plato con contenido
        if not isinstance(chef.plato, Plato) or chef.plato.esta_vacio():
            return False

        # Guardamos el nombre de la receta terminada (será None si es comida cruda)
        receta_entregada = chef.plato.receta_terminada

        # El plato desaparece al entregarse en el mostrador (Sprints 1-4)
        chef.plato = None

        # Si tenemos conectado el tablero (Sprint 4), validamos contra los pedidos activos
        if tablero is not None:
            tablero.entregar_pedido(receta_entregada)

        return True
