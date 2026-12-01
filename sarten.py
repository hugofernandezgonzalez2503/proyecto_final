import pyxel
from estacion import Estacion
from plato import Plato


class Sarten(Estacion):
    """Representa la sartén de la zona inferior de la cocina.

    Recibe ingredientes desde un plato, los cocina y genera 'tortilla' o
    'huevos_rotos' si los ingredientes exactos corresponden a una de esas
    recetas, o una preparación 'quemado' inservible en caso contrario.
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
        """Inicializa la sartén con su posición y los sprites de sus preparaciones.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite de la sartén
        :param imagen_tortilla: tupla (banco, u, v, ancho, alto) del plato con tortilla
        :param imagen_huevos_rotos: tupla (banco, u, v, ancho, alto) del plato con huevos rotos
        :param imagen_quemado: tupla (banco, u, v, ancho, alto) del plato con comida quemada
        """
        super().__init__(x, y, imagen)

        if not isinstance(imagen_tortilla, tuple) or len(imagen_tortilla) != 5:
            raise ValueError("La imagen_tortilla debe ser una tupla de 5 elementos")
        if not isinstance(imagen_huevos_rotos, tuple) or len(imagen_huevos_rotos) != 5:
            raise ValueError("La imagen_huevos_rotos debe ser una tupla de 5 elementos")
        if not isinstance(imagen_quemado, tuple) or len(imagen_quemado) != 5:
            raise ValueError("La imagen_quemado debe ser una tupla de 5 elementos")

        self.__imagen_tortilla = imagen_tortilla
        self.__imagen_huevos_rotos = imagen_huevos_rotos
        self.__imagen_quemado = imagen_quemado
        # Guarda el nombre de la preparación lista ('tortilla', 'huevos_rotos', 'quemado' o None)
        self.__preparacion = None

    @property
    def preparacion(self):
        """Devuelve el nombre de la preparación que hay dentro de la sartén o None.

        :return: 'tortilla', 'huevos_rotos', 'quemado' o None
        """
        return self.__preparacion

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ninguna preparación dentro de la sartén.

        :return: True si está vacía, False si contiene algo
        """
        return self.__preparacion is None

    def __comprobar_receta(self, ingredientes: list) -> str:
        """Comprueba si la lista de ingredientes forma una receta válida de sartén.

        Recetas válidas:
        - 'tortilla': 1 patata cortada + 1 cebolla cortada + 1 huevo
        - 'huevos_rotos': 1 patata cortada + 1 chorizo cortado + 1 huevo

        :param ingredientes: lista de objetos Ingrediente volcados desde el plato
        :return: 'tortilla', 'huevos_rotos' o 'quemado'
        """
        # Ambas recetas de la sartén requieren exactamente 3 ingredientes
        if len(ingredientes) != 3:
            return "quemado"

        tiene_patata_cortada = False
        tiene_cebolla_cortada = False
        tiene_chorizo_cortado = False
        tiene_huevo = False

        for ing in ingredientes:
            if ing.nombre == "patata" and ing.cortado:
                tiene_patata_cortada = True
            elif ing.nombre == "cebolla" and ing.cortado:
                tiene_cebolla_cortada = True
            elif ing.nombre == "chorizo" and ing.cortado:
                tiene_chorizo_cortado = True
            elif ing.nombre == "huevo":
                tiene_huevo = True

        if tiene_patata_cortada and tiene_cebolla_cortada and tiene_huevo:
            return "tortilla"
        elif tiene_patata_cortada and tiene_chorizo_cortado and tiene_huevo:
            return "huevos_rotos"

        return "quemado"

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción del chef con la sartén.

        Reglas del juego:
        - Con plato lleno frente a sartén vacía -> mete los ingredientes,
          procesa la receta y deja el plato vacío en las manos del chef.
        - Con plato vacío frente a sartén con contenido -> saca la preparación
          en el plato del chef.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        # Si el chef no lleva un plato, no puede ni meter ni sacar nada
        if not isinstance(chef.plato, Plato):
            return False

        # Caso 1: el chef lleva un plato con ingredientes y la sartén está vacía
        if self.esta_vacia() and not chef.plato.esta_vacio() and not chef.plato.tiene_receta_lista():
            self.__preparacion = self.__comprobar_receta(chef.plato.ingredientes)
            chef.plato.vaciar()
            return True

        # Caso 2: el chef lleva un plato vacío y la sartén tiene algo listo dentro
        if not self.esta_vacia() and chef.plato.esta_vacio():
            if self.__preparacion == "tortilla":
                chef.plato.completar_receta("tortilla", self.__imagen_tortilla)
            elif self.__preparacion == "huevos_rotos":
                chef.plato.completar_receta("huevos_rotos", self.__imagen_huevos_rotos)
            else:
                chef.plato.completar_receta("quemado", self.__imagen_quemado)
            self.__preparacion = None
            return True

        return False

    def dibujar(self):
        """Dibuja la sartén y, si tiene preparación dentro, muestra su sprite encima."""
        super().dibujar()
        if self.__preparacion == "tortilla":
            imagen_prep = self.__imagen_tortilla
        elif self.__preparacion == "huevos_rotos":
            imagen_prep = self.__imagen_huevos_rotos
        elif self.__preparacion == "quemado":
            imagen_prep = self.__imagen_quemado
        else:
            imagen_prep = None

        if imagen_prep is not None:
            pyxel.blt(
                self._x,
                self._y,
                imagen_prep[0],
                imagen_prep[1],
                imagen_prep[2],
                imagen_prep[3],
                imagen_prep[4],
                0,
            )
