from estacion import Estacion
from plato import Plato
from ingredientes import Ingrediente


class Cajon(Estacion):
    """Representa un cajón de ingredientes en la encimera de la cocina.

    Es una fuente ilimitada de un único ingrediente crudo. Al interactuar
    con él llevando un plato, añade una unidad nueva de ese ingrediente al plato.
    """

    def __init__(
        self,
        x: int,
        y: int,
        imagen: tuple,
        nombre_ingrediente: str,
        necesita_corte: bool,
        imagen_entero: tuple,
        imagen_cortado: tuple = None,
    ):
        """Inicializa el cajón con su posición, sprite y datos del ingrediente que dispensa.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite del cajón
        :param nombre_ingrediente: 'tomate', 'patata', 'cebolla', 'chorizo' o 'huevo'
        :param necesita_corte: True si el ingrediente debe cortarse antes de cocinarse
        :param imagen_entero: tupla (banco, u, v, ancho, alto) del ingrediente entero
        :param imagen_cortado: tupla (banco, u, v, ancho, alto) del ingrediente cortado
        """
        # Llamamos al constructor de la clase madre Estacion
        super().__init__(x, y, imagen)

        validos = ("tomate", "patata", "cebolla", "chorizo", "huevo")
        if not isinstance(nombre_ingrediente, str):
            raise TypeError("El nombre del ingrediente debe ser str")
        if nombre_ingrediente.lower() not in validos:
            raise ValueError("Ingrediente no válido para el cajón: " + nombre_ingrediente)
        if not isinstance(necesita_corte, bool):
            raise TypeError("necesita_corte debe ser bool")
        if not isinstance(imagen_entero, tuple) or len(imagen_entero) != 5:
            raise ValueError("La imagen_entero debe ser una tupla de 5 elementos")
        if imagen_cortado is not None and (not isinstance(imagen_cortado, tuple) or len(imagen_cortado) != 5):
            raise ValueError("La imagen_cortado debe ser una tupla de 5 elementos o None")

        # Atributos privados propios de Cajon (solo lectura mediante @property)
        self.__nombre_ingrediente = nombre_ingrediente.lower()
        self.__necesita_corte = necesita_corte
        self.__imagen_entero = imagen_entero
        self.__imagen_cortado = imagen_cortado

    @property
    def nombre_ingrediente(self) -> str:
        """Devuelve el nombre del ingrediente que contiene este cajón.

        :return: nombre del ingrediente
        """
        return self.__nombre_ingrediente

    def interactuar(self, chef) -> bool:
        """Añade una unidad cruda del ingrediente del cajón al plato del chef.

        Según las reglas del juego, solo funciona si el chef lleva un plato
        (vacío o con otros ingredientes, pero sin una receta ya cocinada).

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se añadió el ingrediente al plato, False en caso contrario
        """
        # Si el chef no lleva un plato en la mano, la tecla de acción no hace nada
        if not isinstance(chef.plato, Plato):
            return False

        # Creamos un nuevo objeto Ingrediente (cada unidad se consume al usarse)
        nuevo_ingrediente = Ingrediente(
            self.__nombre_ingrediente,
            self.__necesita_corte,
            self.__imagen_entero,
            self.__imagen_cortado,
        )

        # anadir_ingrediente devuelve True si se añadió o False si el plato ya tenía receta lista
        return chef.plato.anadir_ingrediente(nuevo_ingrediente)
