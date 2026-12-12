from estacion import Estacion
from plato import Plato


class FuentePlatos(Estacion):
    """Representa la pila de platos vacíos de la zona inferior de la cocina.

    Es una fuente ilimitada de platos vacíos accesible únicamente para el Chef 2.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        imagen_plato_vacio: tuple,
    ):
        """Inicializa la pila de platos con su posición, sprite y sprite del plato."""
        super().__init__(x, y, imagen)

        if not isinstance(imagen_plato_vacio, tuple) or len(imagen_plato_vacio)!=5:
            raise ValueError("La imagen_plato_vacio debe ser una tupla de 5 elementos")

        self.__imagen_plato_vacio=imagen_plato_vacio

    @property
    def imagen_plato_vacio(self) -> tuple:
        """Devuelve la tupla del sprite de plato vacío que genera esta estación."""
        return self.__imagen_plato_vacio

    def interactuar(self, chef) -> bool:
        """Entrega un plato vacío al chef si tiene las manos vacías.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si el chef cogió un plato, False si ya llevaba uno
        """
        if chef.plato is None:
            chef.plato=Plato(self.__imagen_plato_vacio, chef.x, chef.y)
            return True

        return False