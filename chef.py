import pyxel
from plato import Plato

# Constantes del sprite y límites de las zonas de suelo (en píxeles)
TAM_CHEF=16
COLOR_TRANSPARENTE=2
Y_MIN_ZONA_ARRIBA=48
Y_MAX_ZONA_ARRIBA=80
Y_MIN_ZONA_ABAJO=112
Y_MAX_ZONA_ABAJO=144

# Coordenadas U de los sprites según dirección y estado (sin plato / con plato)
SPRITES_SIN_PLATO={
    "abajo": (0, False),
    "arriba": (16, False),
    "derecha": (32, False),
    "izquierda": (32, True),
}

SPRITES_CON_PLATO={
    "abajo": (48, False),
    "arriba": (64, False),
    "derecha": (80, False),
    "izquierda": (80, True),
}


class Chef:
    """Representa un chef del juego Service Rush.

    Gestiona su posición en el suelo de su zona, su dirección, el plato que
    lleva en la mano y la actualización de su sprite en pantalla.
    """

    def __init__(self, x: int, y: int, imagen_x: int, imagen_y: int, plato=None, invertir: bool=False):
        """Inicializa un chef con su posición, sprite base y plato inicial.

        :param x: coordenada X inicial en píxeles dentro del tablero
        :param y: coordenada Y inicial en píxeles dentro del tablero
        :param imagen_x: coordenada U inicial del sprite en resources
        :param imagen_y: coordenada V base de la fila de sprites del chef
        :param plato: objeto Plato inicial o None si empieza con las manos vacías
        :param invertir: True si el sprite inicial debe dibujarse invertido
        """
        if not isinstance(imagen_x, int) or not isinstance(imagen_y, int):
            raise TypeError("imagen_x e imagen_y deben ser enteros")
        if not isinstance(invertir, bool):
            raise TypeError("invertir debe ser bool")

        self.__v_sprite=imagen_y
        self.__direccion="abajo"
        if invertir==True:
            ancho_inicial=-TAM_CHEF
        else:
            ancho_inicial=TAM_CHEF
        self.__imagen=(0, imagen_x, imagen_y, ancho_inicial, TAM_CHEF, COLOR_TRANSPARENTE)
        self.__plato=None

        self.x=x
        self.y=y
        self.plato=plato

    @property
    def x(self) -> int:
        """Devuelve la coordenada X del chef en píxeles."""
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x tiene que ser int")
        if x<0:
            raise ValueError("La x no puede ser negativa")
        self.__x=x

    @property
    def y(self) -> int:
        """Devuelve la coordenada Y del chef en píxeles."""
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y tiene que ser int")
        if y<0:
            raise ValueError("La y no puede ser negativa")
        self.__y=y

    @property
    def direccion(self) -> str:
        """Devuelve la dirección hacia la que mira el chef."""
        return self.__direccion

    @property
    def imagen(self) -> tuple:
        """Devuelve la tupla del sprite actual del chef."""
        return self.__imagen

    @property
    def plato(self):
        """Devuelve el objeto Plato que lleva el chef o None si tiene las manos vacías."""
        return self.__plato

    @plato.setter
    def plato(self, plato):
        if plato is not None and not isinstance(plato, Plato):
            raise TypeError("El atributo plato debe ser un objeto Plato o None")
        self.__plato=plato
        self.__actualizar_imagen()

    def __actualizar_imagen(self):
        """Actualiza la tupla del sprite según la dirección y si lleva plato."""
        if self.__plato is not None:
            tabla=SPRITES_CON_PLATO
        else:
            tabla=SPRITES_SIN_PLATO
        u, invertir=tabla[self.__direccion]
        if invertir==True:
            ancho=-TAM_CHEF
        else:
            ancho=TAM_CHEF
        self.__imagen=(0, u, self.__v_sprite, ancho, TAM_CHEF, COLOR_TRANSPARENTE)

    def mover(self, direccion: str, tamaño_x_tablero: int, tamaño_y_tablero: int):
        """Desplaza al chef 1 píxel en la dirección indicada sin salir de su zona.

        :param direccion: 'izquierda', 'derecha', 'arriba' o 'abajo'
        :param tamaño_x_tablero: ancho del tablero en píxeles
        :param tamaño_y_tablero: alto del tablero en píxeles
        """
        DIRECTIONS=("izquierda", "derecha", "arriba", "abajo")
        if not isinstance(direccion, str):
            raise TypeError("La dirección debe ser una cadena de caracteres")
        if not isinstance(tamaño_x_tablero, int) or tamaño_x_tablero<1:
            raise ValueError("tamaño_x_tablero debe ser un entero positivo")
        if not isinstance(tamaño_y_tablero, int) or tamaño_y_tablero<1:
            raise ValueError("tamaño_y_tablero debe ser un entero positivo")

        direccion=direccion.lower()
        if direccion not in DIRECTIONS:
            raise ValueError("La dirección debe ser 'izquierda', 'derecha', 'arriba', 'abajo'")

        # Actualizamos la dirección y el sprite del chef
        self.__direccion=direccion
        self.__actualizar_imagen()

        # Comprobamos colisiones con bordes, encimeras exteriores y barra central
        if direccion=="derecha" and self.__x+TAM_CHEF<tamaño_x_tablero:
            self.__x+=1
        elif direccion=="izquierda" and self.__x>0:
            self.__x-=1
        elif direccion=="arriba" and ((Y_MIN_ZONA_ARRIBA<self.__y<=Y_MAX_ZONA_ARRIBA) or (Y_MIN_ZONA_ABAJO<self.__y<=Y_MAX_ZONA_ABAJO)):
            self.__y-=1
        elif direccion=="abajo" and ((Y_MIN_ZONA_ARRIBA<=self.__y<Y_MAX_ZONA_ARRIBA) or (Y_MIN_ZONA_ABAJO<=self.__y<Y_MAX_ZONA_ABAJO)):
            self.__y+=1

    def dibujar(self):
        """Dibuja únicamente el sprite del chef (con o sin plato en la mano)."""
        pyxel.blt(self.__x, self.__y, *self.__imagen)