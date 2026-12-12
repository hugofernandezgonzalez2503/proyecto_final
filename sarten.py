import pyxel
from estacion import Estacion
from plato import Plato

# Constantes de la sartén
COLOR_TRANSPARENTE=2
INGREDIENTES_SARTEN=3


class Sarten(Estacion):
    """Representa la sartén de la zona inferior de la cocina.

    Cocina los ingredientes recibidos desde un plato y genera 'tortilla',
    'huevos_rotos' o 'quemado' según la combinación introducida.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        imagen_tortilla: tuple,
        imagen_huevos_rotos: tuple,
        imagen_quemado: tuple,
    ):
        """Inicializa la sartén con su posición y los sprites de sus preparaciones."""
        super().__init__(x, y, imagen)

        if not isinstance(imagen_tortilla, tuple) or len(imagen_tortilla)!=5:
            raise ValueError("La imagen_tortilla debe ser una tupla de 5 elementos")
        if not isinstance(imagen_huevos_rotos, tuple) or len(imagen_huevos_rotos)!=5:
            raise ValueError("La imagen_huevos_rotos debe ser una tupla de 5 elementos")
        if not isinstance(imagen_quemado, tuple) or len(imagen_quemado)!=5:
            raise ValueError("La imagen_quemado debe ser una tupla de 5 elementos")

        self.__imagen_tortilla=imagen_tortilla
        self.__imagen_huevos_rotos=imagen_huevos_rotos
        self.__imagen_quemado=imagen_quemado
        self.__preparacion=None

    @property
    def preparacion(self):
        """Devuelve el nombre de la preparación que hay dentro o None."""
        return self.__preparacion

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ninguna preparación dentro de la sartén."""
        return self.__preparacion is None

    def __comprobar_receta(self, ingredientes: list) -> str:
        """Comprueba si la lista de ingredientes forma una receta válida de sartén."""
        if len(ingredientes)!=INGREDIENTES_SARTEN:
            return "quemado"

        tiene_patata_cortada=False
        tiene_cebolla_cortada=False
        tiene_chorizo_cortado=False
        tiene_huevo=False

        for ing in ingredientes:
            if ing.nombre=="patata" and ing.cortado:
                tiene_patata_cortada=True
            elif ing.nombre=="cebolla" and ing.cortado:
                tiene_cebolla_cortada=True
            elif ing.nombre=="chorizo" and ing.cortado:
                tiene_chorizo_cortado=True
            elif ing.nombre=="huevo":
                tiene_huevo=True

        if tiene_patata_cortada and tiene_cebolla_cortada and tiene_huevo:
            return "tortilla"
        elif tiene_patata_cortada and tiene_chorizo_cortado and tiene_huevo:
            return "huevos_rotos"

        return "quemado"

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la sartén.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        if not isinstance(chef.plato, Plato):
            return False

        # Plato lleno + sartén vacía -> mete los ingredientes y cocina
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            self.__preparacion=self.__comprobar_receta(chef.plato.ingredientes)
            chef.plato.vaciar()
            return True

        # Plato vacío + sartén con contenido -> saca la preparación en el plato
        if not self.esta_vacia() and chef.plato.esta_vacio():
            if self.__preparacion=="tortilla":
                chef.plato.completar_receta("tortilla", self.__imagen_tortilla)
            elif self.__preparacion=="huevos_rotos":
                chef.plato.completar_receta("huevos_rotos", self.__imagen_huevos_rotos)
            else:
                chef.plato.completar_receta("quemado", self.__imagen_quemado)
            self.__preparacion=None
            return True

        return False

    def dibujar(self):
        """Dibuja la sartén y, si tiene preparación dentro, muestra su sprite encima."""
        super().dibujar()
        if self.__preparacion=="tortilla":
            imagen_prep=self.__imagen_tortilla
        elif self.__preparacion=="huevos_rotos":
            imagen_prep=self.__imagen_huevos_rotos
        elif self.__preparacion=="quemado":
            imagen_prep=self.__imagen_quemado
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