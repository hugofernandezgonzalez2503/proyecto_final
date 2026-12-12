from estacion import Estacion
from plato import Plato


class TablaDeCortar(Estacion):
    """Representa una tabla de cortar de la cocina (una en cada zona).

    Permite dejar los ingredientes de un plato para cortarlos todos a la vez
    y recogerlos después con un plato vacío.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa la tabla de cortar con su posición y sprite."""
        super().__init__(x, y, imagen)
        # Lista privada con los ingredientes apoyados sobre la tabla
        self.__ingredientes=[]

    @property
    def ingredientes(self) -> list:
        """Devuelve la lista de ingredientes que hay sobre la tabla."""
        return self.__ingredientes

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ningún ingrediente sobre la tabla de cortar."""
        return len(self.__ingredientes)==0

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la tabla de cortar.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        if not isinstance(chef.plato, Plato):
            return False

        # Plato lleno + tabla vacía -> deja los ingredientes y corta los cortables
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            for ing in chef.plato.ingredientes:
                ing.cortar()
                ing.x=self._x
                ing.y=self._y
                self.__ingredientes.append(ing)

            chef.plato.vaciar()
            return True

        # Plato vacío + tabla con ingredientes -> recoge todo en el plato
        if not self.esta_vacia() and chef.plato.esta_vacio():
            for ing in self.__ingredientes:
                chef.plato.anadir_ingrediente(ing)

            self.__ingredientes=[]
            return True

        return False

    def dibujar(self):
        """Dibuja la tabla de cortar y los ingredientes que tenga encima."""
        super().dibujar()
        for ing in self.__ingredientes:
            ing.dibujar()