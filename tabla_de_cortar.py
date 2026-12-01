import pyxel
from estacion import Estacion
from plato import Plato


class TablaDeCortar(Estacion):
    """Representa una tabla de cortar de la cocina (una en cada zona).

    Permite dejar los ingredientes de un plato para cortarlos todos a la vez
    y recogerlos después con un plato vacío.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa la tabla de cortar con su posición y sprite.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite de la tabla
        """
        super().__init__(x, y, imagen)
        # Lista privada con los ingredientes que están sobre la tabla
        self.__ingredientes = []

    @property
    def ingredientes(self) -> list:
        """Devuelve la lista de ingredientes que hay actualmente sobre la tabla.

        :return: lista de objetos Ingrediente
        """
        return self.__ingredientes

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ningún ingrediente sobre la tabla de cortar.

        :return: True si está vacía, False si contiene ingredientes
        """
        return len(self.__ingredientes) == 0

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la tabla de cortar.

        Reglas del juego:
        - Con plato lleno frente a tabla vacía -> deja todos los ingredientes
          en la tabla, corta todos los que se pueden cortar y deja el plato
          vacío en las manos del chef.
        - Con plato vacío frente a tabla con ingredientes -> saca todo lo que
          hay en la tabla dentro del plato del chef.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        # Si el chef no lleva un plato en la mano, no puede interactuar con la tabla
        if not isinstance(chef.plato, Plato):
            return False

        # Caso 1: tabla vacía y chef con plato lleno (sin receta ya cocinada)
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            for ing in chef.plato.ingredientes:
                # Corta el ingrediente si necesita corte (ej. huevo no se altera)
                ing.cortar()
                ing.x = self._x
                ing.y = self._y
                self.__ingredientes.append(ing)

            # El chef se queda con el plato vacío en las manos
            chef.plato.vaciar()
            return True

        # Caso 2: tabla con ingredientes y chef con plato vacío
        if not self.esta_vacia() and chef.plato.esta_vacio():
            for ing in self.__ingredientes:
                chef.plato.anadir_ingrediente(ing)

            self.__ingredientes = []
            return True

        return False

    def dibujar(self):
        """Dibuja la tabla de cortar y los ingredientes que tenga encima."""
        super().dibujar()
        for ing in self.__ingredientes:
            ing.dibujar()
