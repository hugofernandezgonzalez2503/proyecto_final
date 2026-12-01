import pyxel
from plato import Plato


class Estacion:
    """Clase madre que representa cualquier estación o casilla de encimera de la cocina.

    Por defecto actúa como una encimera libre: puede contener un único objeto
    (un plato) y permite dejarlo, cogerlo o volcar el contenido de un plato
    sobre otro que ya esté apoyado en ella.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa una estación con su posición en pantalla y su sprite.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite en Pyxel
        """
        if not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("Las coordenadas x e y deben ser enteros")
        if x < 0 or y < 0:
            raise ValueError("Las coordenadas x e y no pueden ser negativas")
        if not isinstance(imagen, tuple) or len(imagen) != 5:
            raise ValueError("La imagen debe ser una tupla de 5 elementos")

        # Usamos atributos protegidos (_atributo) para que las clases hijas
        # puedan acceder a ellos directamente (Tema 6.III)
        self._x = x
        self._y = y
        self._imagen = imagen
        # Cada estación contiene como máximo un elemento a la vez (None si está vacía)
        self._objeto = None

    @property
    def x(self) -> int:
        """Devuelve la coordenada X de la estación.

        :return: posición X en píxeles
        """
        return self._x

    @property
    def y(self) -> int:
        """Devuelve la coordenada Y de la estación.

        :return: posición Y en píxeles
        """
        return self._y

    @property
    def imagen(self) -> tuple:
        """Devuelve la tupla del sprite de la estación.

        :return: tupla (banco, u, v, ancho, alto)
        """
        return self._imagen

    @property
    def objeto(self):
        """Devuelve el objeto apoyado actualmente en la estación (o None).

        :return: objeto contenido o None
        """
        return self._objeto

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ningún elemento encima de la estación.

        :return: True si está libre, False si contiene algo
        """
        return self._objeto is None

    def colocar_objeto(self, objeto) -> bool:
        """Coloca un elemento en la estación si está vacía y actualiza su posición.

        :param objeto: objeto a colocar (por ejemplo, un Plato)
        :return: True si se colocó, False si la estación ya estaba ocupada
        """
        if self.esta_vacia() and objeto is not None:
            self._objeto = objeto
            self._objeto.x = self._x
            self._objeto.y = self._y
            return True
        return False

    def quitar_objeto(self):
        """Retira y devuelve el objeto que había en la estación.

        :return: el objeto retirado o None si estaba vacía
        """
        objeto = self._objeto
        self._objeto = None
        return objeto

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción por defecto (encimera libre o superficie de paso).

        Reglas del juego aplicadas:
        - Manos vacías + estación con plato -> el chef coge el plato.
        - Con plato + superficie libre -> el chef deja el plato ahí.
        - Con plato lleno + estación con plato -> vuelca el contenido en el otro plato.

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        # Caso 1: el chef tiene las manos vacías y hay un plato en la encimera
        if chef.plato is None:
            if isinstance(self._objeto, Plato):
                chef.plato = self.quitar_objeto()
                return True
            return False

        # Caso 2: el chef lleva un plato y la encimera está libre
        if self.esta_vacia():
            self.colocar_objeto(chef.plato)
            chef.plato = None
            return True

        # Caso 3: el chef lleva un plato lleno y en la encimera ya hay otro plato
        if isinstance(self._objeto, Plato) and not chef.plato.esta_vacio():
            return chef.plato.volcar_en(self._objeto)

        return False

    def dibujar(self):
        """Dibuja la estación y, si tiene un objeto encima, lo dibuja encima."""
        pyxel.blt(
            self._x,
            self._y,
            self._imagen[0],
            self._imagen[1],
            self._imagen[2],
            self._imagen[3],
            self._imagen[4],
        )
        # Si hay un plato u otro elemento apoyado, se dibuja encima de la estación
        if self._objeto is not None:
            self._objeto.dibujar()
