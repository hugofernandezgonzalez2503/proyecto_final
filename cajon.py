from estacion import Estacion
from plato import Plato
from ingredientes import Ingrediente, INGREDIENTES_VALIDOS


class Cajon(Estacion):
    """Representa un cajón de ingredientes en la encimera de la cocina.

    Es una fuente ilimitada de un ingrediente crudo que se añade al plato del chef.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        nombre_ingrediente: str,
        necesita_corte: bool,
        imagen_entero: tuple,
        imagen_cortado: tuple=None,
    ):
        """Inicializa el cajón con su posición, sprite y datos del ingrediente."""
        super().__init__(x, y, imagen)

        if not isinstance(nombre_ingrediente, str):
            raise TypeError("El nombre del ingrediente debe ser str")
        if nombre_ingrediente.lower() not in INGREDIENTES_VALIDOS:
            raise ValueError("Ingrediente no válido para el cajón: "+nombre_ingrediente)
        if not isinstance(necesita_corte, bool):
            raise TypeError("necesita_corte debe ser bool")
        if not isinstance(imagen_entero, tuple) or len(imagen_entero)!=5:
            raise ValueError("La imagen_entero debe ser una tupla de 5 elementos")
        if imagen_cortado is not None and (not isinstance(imagen_cortado, tuple) or len(imagen_cortado)!=5):
            raise ValueError("La imagen_cortado debe ser una tupla de 5 elementos o None")

        self.__nombre_ingrediente=nombre_ingrediente.lower()
        self.__necesita_corte=necesita_corte
        self.__imagen_entero=imagen_entero
        self.__imagen_cortado=imagen_cortado

    @property
    def nombre_ingrediente(self) -> str:
        """Devuelve el nombre del ingrediente que dispensa este cajón."""
        return self.__nombre_ingrediente

    def interactuar(self, chef) -> bool:
        """Añade una unidad cruda del ingrediente al plato del chef.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se añadió el ingrediente al plato, False en caso contrario
        """
        if not isinstance(chef.plato, Plato):
            return False

        nuevo_ingrediente=Ingrediente(
            self.__nombre_ingrediente,
            self.__necesita_corte,
            self.__imagen_entero,
            self.__imagen_cortado,
        )

        return chef.plato.anadir_ingrediente(nuevo_ingrediente)