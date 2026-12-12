import pyxel

# Constantes del plato y transparencia
IMAGEN_PLATO_POR_DEFECTO=(0, 0, 48, 16, 16)
COLOR_TRANSPARENTE=2


class Plato:
    """Representa un plato en el juego Service Rush.

    Un plato puede estar vacío, contener ingredientes crudos/cortados o
    contener una receta ya preparada para entregar.
    """

    def __init__(
        self,
        imagen_vacio: tuple=IMAGEN_PLATO_POR_DEFECTO,
        x: int=0,
        y: int=0,
    ):
        """Inicializa un plato vacío.

        :param imagen_vacio: tupla (banco, u, v, ancho, alto) del plato vacío
        :param x: posición x en píxeles (cuando está apoyado en una estación)
        :param y: posición y en píxeles (cuando está apoyado en una estación)
        """
        self.x=x
        self.y=y
        self.imagen_vacio=imagen_vacio
        self.imagen=imagen_vacio
        # Lista de ingredientes depositados en el plato antes de cocinarse
        self.__ingredientes=[]
        # Nombre de la receta terminada o None si aún no está procesada
        self.__receta_terminada=None

    @property
    def x(self) -> int:
        """Devuelve la coordenada X del plato en píxeles."""
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x tiene que ser int")
        elif x<0:
            raise ValueError("La x no puede ser negativa")
        else:
            self.__x=x

    @property
    def y(self) -> int:
        """Devuelve la coordenada Y del plato en píxeles."""
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y tiene que ser int")
        elif y<0:
            raise ValueError("La y no puede ser negativa")
        else:
            self.__y=y

    @property
    def imagen_vacio(self) -> tuple:
        """Devuelve la tupla del sprite del plato vacío."""
        return self.__imagen_vacio

    @imagen_vacio.setter
    def imagen_vacio(self, imagen: tuple):
        if not isinstance(imagen, tuple):
            raise TypeError("La imagen tiene que ser una tupla")
        elif len(imagen)!=5:
            raise ValueError("La imagen tiene que ser una tupla con 5 elementos")
        else:
            self.__imagen_vacio=imagen

    @property
    def imagen(self) -> tuple:
        """Devuelve la tupla del sprite actual del plato."""
        return self.__imagen

    @imagen.setter
    def imagen(self, imagen: tuple):
        if not isinstance(imagen, tuple):
            raise TypeError("La imagen tiene que ser una tupla")
        elif len(imagen)!=5:
            raise ValueError("La imagen tiene que ser una tupla con 5 elementos")
        else:
            self.__imagen=imagen

    @property
    def ingredientes(self) -> list:
        """Devuelve la lista de objetos Ingrediente que contiene el plato."""
        return self.__ingredientes

    @property
    def receta_terminada(self):
        """Devuelve el nombre de la receta terminada o None si no lo está."""
        return self.__receta_terminada

    def esta_vacio(self) -> bool:
        """Comprueba si el plato no tiene ni ingredientes ni receta terminada.

        :return: True si está vacío, False si tiene contenido
        """
        return len(self.__ingredientes)==0 and self.__receta_terminada is None

    def tiene_receta_lista(self) -> bool:
        """Comprueba si el plato contiene una receta ya preparada.

        :return: True si hay una preparación terminada, False en caso contrario
        """
        return self.__receta_terminada is not None

    def anadir_ingrediente(self, ingrediente) -> bool:
        """Añade un ingrediente al plato si no contiene ya una receta terminada.

        :param ingrediente: objeto de la clase Ingrediente
        :return: True si se añadió correctamente, False si no se pudo añadir
        """
        if self.tiene_receta_lista():
            return False

        self.__ingredientes.append(ingrediente)
        return True

    def volcar_en(self, otro_plato) -> bool:
        """Pasa todo el contenido de este plato a otro plato apoyado en una estación.

        :param otro_plato: objeto Plato destino
        :return: True si se traspasó el contenido, False en caso contrario
        """
        if not isinstance(otro_plato, Plato):
            raise TypeError("El destino debe ser un objeto Plato")

        # No volcamos si está vacío o si alguno contiene ya una receta cocinada
        if self.esta_vacio() or self.tiene_receta_lista() or otro_plato.tiene_receta_lista():
            return False

        for ing in self.__ingredientes:
            otro_plato.anadir_ingrediente(ing)

        self.vaciar()
        return True

    def completar_receta(self, nombre_receta: str, imagen_receta: tuple):
        """Sustituye los ingredientes por la preparación terminada y cambia su sprite.

        :param nombre_receta: nombre de la receta ('gazpacho', 'tortilla', etc.)
        :param imagen_receta: tupla (banco, u, v, ancho, alto) del plato emplatado
        """
        if not isinstance(nombre_receta, str):
            raise TypeError("El nombre de la receta debe ser str")
        if not isinstance(imagen_receta, tuple) or len(imagen_receta)!=5:
            raise ValueError("La imagen de la receta debe ser una tupla de 5 elementos")

        self.__ingredientes=[]
        self.__receta_terminada=nombre_receta
        self.imagen=imagen_receta

    def vaciar(self):
        """Vacía el contenido del plato y restaura su sprite de plato vacío."""
        self.__ingredientes=[]
        self.__receta_terminada=None
        self.imagen=self.__imagen_vacio

    def dibujar(self):
        """Dibuja el plato en su superficie y, si tiene ingredientes crudos/cortados, los muestra encima."""
        pyxel.blt(
            self.x,
            self.y,
            self.imagen[0],
            self.imagen[1],
            self.imagen[2],
            self.imagen[3],
            self.imagen[4],
            COLOR_TRANSPARENTE,
        )
        # Cuando está apoyado en una superficie, se visualizan los ingredientes que lleva dentro
        if not self.tiene_receta_lista():
            for ing in self.__ingredientes:
                ing.x=self.x
                ing.y=self.y
                ing.dibujar()