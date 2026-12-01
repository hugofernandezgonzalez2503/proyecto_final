import pyxel


class Ingrediente:
    """Representa un ingrediente en el juego Service Rush.

    Gestiona su nombre, si requiere corte, su estado actual (entero o cortado)
    y el sprite correspondiente a cada estado.
    """

    def __init__(
        self,
        nombre: str,
        necesita_corte: bool,
        imagen_entero: tuple,
        imagen_cortado: tuple = None,
        x: int = 0,
        y: int = 0,
    ):
        """Inicializa un ingrediente en estado entero (crudo).

        :param nombre: 'tomate', 'patata', 'cebolla', 'chorizo' o 'huevo'
        :param necesita_corte: True si debe cortarse en la tabla, False si va directo
        :param imagen_entero: tupla (banco, u, v, ancho, alto) del sprite entero
        :param imagen_cortado: tupla (banco, u, v, ancho, alto) del sprite cortado
        :param x: posición x en píxeles en la pantalla
        :param y: posición y en píxeles en la pantalla
        """
        self.nombre = nombre
        self.necesita_corte = necesita_corte
        self.imagen_entero = imagen_entero
        self.imagen_cortado = imagen_cortado
        self.x = x
        self.y = y
        # Todo ingrediente sale entero de su cajón
        self.__cortado = False
        self.__imagen = self.imagen_entero

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        validos = ("tomate", "patata", "cebolla", "chorizo", "huevo")
        if not isinstance(nombre, str):
            raise TypeError("El nombre del ingrediente debe ser str")
        elif nombre.lower() not in validos:
            raise ValueError("Ingrediente no válido: " + nombre)
        else:
            self.__nombre = nombre.lower()

    @property
    def necesita_corte(self) -> bool:
        return self.__necesita_corte

    @necesita_corte.setter
    def necesita_corte(self, necesita_corte: bool):
        if not isinstance(necesita_corte, bool):
            raise TypeError("necesita_corte debe ser bool")
        else:
            self.__necesita_corte = necesita_corte

    @property
    def imagen_entero(self) -> tuple:
        return self.__imagen_entero

    @imagen_entero.setter
    def imagen_entero(self, imagen: tuple):
        if not isinstance(imagen, tuple):
            raise TypeError("La imagen entero tiene que ser una tupla")
        elif len(imagen) != 5:
            raise ValueError("La imagen entero tiene que tener 5 elementos")
        else:
            self.__imagen_entero = imagen

    @property
    def imagen_cortado(self):
        return self.__imagen_cortado

    @imagen_cortado.setter
    def imagen_cortado(self, imagen):
        if imagen is None:
            self.__imagen_cortado = None
        elif not isinstance(imagen, tuple):
            raise TypeError("La imagen cortado tiene que ser una tupla o None")
        elif len(imagen) != 5:
            raise ValueError("La imagen cortado tiene que tener 5 elementos")
        else:
            self.__imagen_cortado = imagen

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x tiene que ser int")
        elif x < 0:
            raise ValueError("La x no puede ser negativa")
        else:
            self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y tiene que ser int")
        elif y < 0:
            raise ValueError("La y no puede ser negativa")
        else:
            self.__y = y

    @property
    def cortado(self) -> bool:
        """Atributo de solo lectura que indica si el ingrediente ya está cortado.

        :return: True si está cortado, False si sigue entero
        """
        return self.__cortado

    @property
    def imagen(self) -> tuple:
        """Atributo de solo lectura con la tupla del sprite actual.

        :return: tupla (banco, u, v, ancho, alto)
        """
        return self.__imagen

    def cortar(self) -> bool:
        """Corta el ingrediente si necesita corte y aún está entero.

        Actualiza automáticamente su sprite al de ingrediente cortado.

        :return: True si se cortó, False si no necesitaba corte o ya estaba cortado
        """
        if self.necesita_corte and not self.__cortado:
            self.__cortado = True
            if self.imagen_cortado is not None:
                self.__imagen = self.imagen_cortado
            return True
        return False

    def esta_listo_para_cocinar(self) -> bool:
        """Comprueba si el ingrediente cumple el estado necesario para ir al aparato.

        :return: True si no necesita corte (ej. huevo) o si ya está cortado
        """
        return (not self.necesita_corte) or self.__cortado

    def __eq__(self, otro) -> bool:
        """Dos ingredientes son iguales si tienen el mismo nombre y estado de corte.

        :param otro: otro objeto Ingrediente
        :return: True si coinciden en nombre y estado, False en caso contrario
        """
        if isinstance(otro, Ingrediente):
            return self.nombre == otro.nombre and self.cortado == otro.cortado
        return NotImplemented

    def __str__(self) -> str:
        estado = "cortado" if self.__cortado else "entero"
        return self.nombre + " (" + estado + ")"

    def __repr__(self) -> str:
        return self.__str__()

    def dibujar(self):
        """Dibuja el ingrediente en pantalla según su estado actual."""
        pyxel.blt(
            self.x,
            self.y,
            self.__imagen[0],
            self.__imagen[1],
            self.__imagen[2],
            self.__imagen[3],
            self.__imagen[4],
        )
