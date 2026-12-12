import pyxel
from estacion import Estacion
from plato import Plato

# Constantes de la batidora
COLOR_TRANSPARENTE=2
INGREDIENTES_GAZPACHO=2


class Batidora(Estacion):
    """Representa la batidora de la zona superior de la cocina.

    Tritura los ingredientes recibidos desde un plato y genera 'gazpacho' si
    contiene exactamente 1 tomate cortado y 1 cebolla cortada, o 'triturado'
    en caso contrario.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        imagen_gazpacho: tuple,
        imagen_triturado: tuple,
    ):
        """Inicializa la batidora con su posición y los sprites de sus preparaciones."""
        super().__init__(x, y, imagen)

        if not isinstance(imagen_gazpacho, tuple) or len(imagen_gazpacho)!=5:
            raise ValueError("La imagen_gazpacho debe ser una tupla de 5 elementos")
        if not isinstance(imagen_triturado, tuple) or len(imagen_triturado)!=5:
            raise ValueError("La imagen_triturado debe ser una tupla de 5 elementos")

        self.__imagen_gazpacho=imagen_gazpacho
        self.__imagen_triturado=imagen_triturado
        self.__preparacion=None

    @property
    def preparacion(self):
        """Devuelve el nombre de la preparación que hay dentro o None."""
        return self.__preparacion

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ninguna preparación dentro de la batidora."""
        return self.__preparacion is None

    def __comprobar_receta(self, ingredientes: list) -> str:
        """Comprueba si la lista de ingredientes forma un gazpacho válido."""
        if len(ingredientes)!=INGREDIENTES_GAZPACHO:
            return "triturado"

        tiene_tomate_cortado=False
        tiene_cebolla_cortada=False

        for ing in ingredientes:
            if ing.nombre=="tomate" and ing.cortado:
                tiene_tomate_cortado=True
            elif ing.nombre=="cebolla" and ing.cortado:
                tiene_cebolla_cortada=True

        if tiene_tomate_cortado and tiene_cebolla_cortada:
            return "gazpacho"
        return "triturado"

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la batidora.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        if not isinstance(chef.plato, Plato):
            return False

        # Plato lleno + batidora vacía -> mete los ingredientes y procesa
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            self.__preparacion=self.__comprobar_receta(chef.plato.ingredientes)
            chef.plato.vaciar()
            return True

        # Plato vacío + batidora con contenido -> saca la preparación en el plato
        if not self.esta_vacia() and chef.plato.esta_vacio():
            if self.__preparacion=="gazpacho":
                chef.plato.completar_receta("gazpacho", self.__imagen_gazpacho)
            else:
                chef.plato.completar_receta("triturado", self.__imagen_triturado)
            self.__preparacion=None
            return True

        return False

    def dibujar(self):
        """Dibuja la batidora y, si tiene preparación dentro, un indicador visual."""
        super().dibujar()
        if self.__preparacion=="gazpacho":
            imagen_prep=self.__imagen_gazpacho
        elif self.__preparacion=="triturado":
            imagen_prep=self.__imagen_triturado
        else:
            imagen_prep=None

        if imagen_prep is not None:
            pyxel.blt(
                self._x,
                self._y,
                imagen_prep[0],
                imagen_prep[1],
                imagen_prep[2],
                imagen_prep[3],
                imagen_prep[4],
                COLOR_TRANSPARENTE,
            )