import pyxel
from estacion import Estacion
from plato import Plato


class Batidora(Estacion):
    """Representa la batidora de la zona superior de la cocina.

    Recibe ingredientes desde un plato, los tritura al instante y genera
    'gazpacho' si los ingredientes exactos corresponden a esa receta, o una
    mezcla 'triturado' inservible en caso contrario.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        imagen_gazpacho: tuple,
        imagen_triturado: tuple,
    ):
        """Inicializa la batidora con su posición y los sprites de sus preparaciones.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite de la batidora
        :param imagen_gazpacho: tupla (banco, u, v, ancho, alto) del plato con gazpacho
        :param imagen_triturado: tupla (banco, u, v, ancho, alto) del plato con mezcla fallida
        """
        super().__init__(x, y, imagen)

        if not isinstance(imagen_gazpacho, tuple) or len(imagen_gazpacho) != 5:
            raise ValueError("La imagen_gazpacho debe ser una tupla de 5 elementos")
        if not isinstance(imagen_triturado, tuple) or len(imagen_triturado) != 5:
            raise ValueError("La imagen_triturado debe ser una tupla de 5 elementos")

        self.__imagen_gazpacho = imagen_gazpacho
        self.__imagen_triturado = imagen_triturado
        # Guarda el nombre de la preparación lista ('gazpacho', 'triturado' o None)
        self.__preparacion = None

    @property
    def preparacion(self):
        """Devuelve el nombre de la preparación que hay dentro de la batidora o None.

        :return: 'gazpacho', 'triturado' o None
        """
        return self.__preparacion

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ninguna preparación dentro de la batidora.

        :return: True si está vacía, False si contiene algo
        """
        return self.__preparacion is None

    def __comprobar_receta(self, ingredientes: list) -> str:
        """Comprueba si la lista de ingredientes forma un gazpacho válido.

        Receta válida: exactamente 1 tomate cortado y 1 cebolla cortada.

        :param ingredientes: lista de objetos Ingrediente volcados desde el plato
        :return: 'gazpacho' si es válido, 'triturado' si no cumple la receta
        """
        # El gazpacho requiere exactamente 2 ingredientes
        if len(ingredientes) != 2:
            return "triturado"

        tiene_tomate_cortado = False
        tiene_cebolla_cortada = False

        for ing in ingredientes:
            if ing.nombre == "tomate" and ing.cortado:
                tiene_tomate_cortado = True
            elif ing.nombre == "cebolla" and ing.cortado:
                tiene_cebolla_cortada = True

        if tiene_tomate_cortado and tiene_cebolla_cortada:
            return "gazpacho"
        return "triturado"

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la batidora.

        Reglas del juego:
        - Con plato lleno frente a batidora vacía -> mete los ingredientes,
          procesa la receta y deja el plato vacío en las manos del chef.
        - Con plato vacío frente a batidora con contenido -> saca la preparación
          en el plato del chef.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        # Si el chef no lleva un plato, no puede ni meter ni sacar nada
        if not isinstance(chef.plato, Plato):
            return False

        # Caso 1: el chef lleva un plato con ingredientes y la batidora está vacía
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            self.__preparacion = self.__comprobar_receta(chef.plato.ingredientes)
            chef.plato.vaciar()
            return True

        # Caso 2: el chef lleva un plato vacío y la batidora tiene algo listo dentro
        if not self.esta_vacia() and chef.plato.esta_vacio():
            if self.__preparacion == "gazpacho":
                chef.plato.completar_receta("gazpacho", self.__imagen_gazpacho)
            else:
                chef.plato.completar_receta("triturado", self.__imagen_triturado)
            self.__preparacion = None
            return True

        return False

    def dibujar(self):
        """Dibuja la batidora y, si tiene preparación dentro, un indicador visual."""
        super().dibujar()
        # Si hay algo dentro de la batidora, dibujamos su icono reducido o encima
        if self.__preparacion == "gazpacho":
            pyxel.blt(
                self._x,
                self._y,
                self.__imagen_gazpacho[0],
                self.__imagen_gazpacho[1],
                self.__imagen_gazpacho[2],
                self.__imagen_gazpacho[3],
                self.__imagen_gazpacho[4],
                0,
            )
        elif self.__preparacion == "triturado":
            pyxel.blt(
                self._x,
                self._y,
                self.__imagen_triturado[0],
                self.__imagen_triturado[1],
                self.__imagen_triturado[2],
                self.__imagen_triturado[3],
                self.__imagen_triturado[4],
                0,
            )
