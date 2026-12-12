import pyxel
from plato import Plato


class Estacion:
    """Clase madre que representa cualquier estación o casilla de encimera de la cocina.

    Por defecto actúa como encimera libre o superficie de paso: contiene como máximo
    un objeto (un Plato) y permite cogerlo, dejarlo o volcar comida entre platos.
    """

    def __init__(self, x: int, y: int, imagen: tuple):
        """Inicializa una estación con su posición en pantalla y su sprite.

        :param x: coordenada X en píxeles dentro del tablero
        :param y: coordenada Y en píxeles dentro del tablero
        :param imagen: tupla (banco, u, v, ancho, alto) del sprite en Pyxel
        """
        if not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("Las coordenadas x e y deben ser enteros")
        if x<0 or y<0:
            raise ValueError("Las coordenadas x e y no pueden ser negativas")
        if not isinstance(imagen, tuple) or len(imagen)!=5:
            raise ValueError("La imagen debe ser una tupla de 5 elementos")

        self._x=x
        self._y=y
        self._imagen=imagen
        self._objeto=None

    @property
    def x(self) -> int:
        """Devuelve la coordenada X de la estación."""
        return self._x

    @property
    def y(self) -> int:
        """Devuelve la coordenada Y de la estación."""
        return self._y

    @property
    def imagen(self) -> tuple:
        """Devuelve la tupla del sprite de la estación."""
        return self._imagen

    @property
    def objeto(self):
        """Devuelve el objeto apoyado actualmente en la estación o None."""
        return self._objeto

    def esta_vacia(self) -> bool:
        """Comprueba si no hay ningún elemento encima de la estación."""
        return self._objeto is None

    def colocar_objeto(self, objeto) -> bool:
        """Coloca un objeto en la estación si está libre y actualiza sus coordenadas.

        :param objeto: objeto a apoyar (por ejemplo, un Plato)
        :return: True si se colocó, False si la estación estaba ocupada
        """
        if self.esta_vacia() and objeto is not None:
            self._objeto=objeto
            self._objeto.x=self._x
            self._objeto.y=self._y
            return True
        return False

    def quitar_objeto(self):
        """Retira y devuelve el objeto que había apoyado en la estación."""
        objeto=self._objeto
        self._objeto=None
        return objeto

    def interactuar(self, chef) -> bool:
        """Gestiona la interacción por defecto (encimera libre o superficie de paso).

        :param chef: objeto de la clase Chef que pulsa la tecla de acción
        :return: True si se realizó alguna acción, False en caso contrario
        """
        # Manos vacías + estación con plato -> el chef coge el plato
        if chef.plato is None:
            if isinstance(self._objeto, Plato):
                chef.plato=self.quitar_objeto()
                return True
            return False

        # Con plato + superficie libre -> el chef deja el plato ahí
        if self.esta_vacia():
            self.colocar_objeto(chef.plato)
            chef.plato=None
            return True

        # Con plato lleno + estación con otro plato -> vuelca el contenido
        if isinstance(self._objeto, Plato) and not chef.plato.esta_vacio():
            return chef.plato.volcar_en(self._objeto)

        return False

    def dibujar(self):
        """Dibuja la estación y, si tiene un objeto encima, lo dibuja sobre ella."""
        pyxel.blt(
            self._x,
            self._y,
            self._imagen[0],
            self._imagen[1],
            self._imagen[2],
            self._imagen[3],
            self._imagen[4],
        )
        if self._objeto is not None:
            self._objeto.dibujar()