import pyxel

# Constantes de configuración de cada receta y dimensiones de la comanda
FPS=30
ANCHO_COMANDA=44
ALTO_COMANDA=30
COLOR_TRANSPARENTE=2
UMBRAL_TIEMPO_CRITICO=10

RECETAS_CONFIG={
    "gazpacho": {
        "nombre_mostrar": "GAZPACHO",
        "tiempo": 48*FPS,
        "puntos": 10,
        "penalizacion": 5,
        "imagen_plato": (0, 16, 48, 16, 16),
    },
    "tortilla": {
        "nombre_mostrar": "TORTILLA",
        "tiempo": 60*FPS,
        "puntos": 12,
        "penalizacion": 6,
        "imagen_plato": (0, 32, 48, 16, 16),
    },
    "huevos_rotos": {
        "nombre_mostrar": "HUEVOS ROTOS",
        "tiempo": 60*FPS,
        "puntos": 12,
        "penalizacion": 6,
        "imagen_plato": (0, 48, 48, 16, 16),
    },
}


class Pedido:
    """Representa una comanda activa en el tablero superior de Service Rush.

    Almacena la receta solicitada, sus puntos, su penalización por caducidad,
    el sprite del plato terminado y los fotogramas restantes antes de que expire.
    """

    def __init__(self, receta: str):
        """Inicializa un pedido con su receta, puntuación y contador de tiempo.

        :param receta: 'gazpacho', 'tortilla' o 'huevos_rotos'
        """
        if receta not in RECETAS_CONFIG:
            raise ValueError("Receta no válida para pedido: "+str(receta))

        datos=RECETAS_CONFIG[receta]
        self.__receta=receta
        self.__nombre_mostrar=datos["nombre_mostrar"]
        self.__tiempo_restante=datos["tiempo"]
        self.__puntos=datos["puntos"]
        self.__penalizacion=datos["penalizacion"]
        self.__imagen_plato=datos["imagen_plato"]

    @property
    def receta(self) -> str:
        """Devuelve el identificador interno de la receta del pedido."""
        return self.__receta

    @property
    def puntos(self) -> int:
        """Devuelve los puntos que otorga completar este pedido."""
        return self.__puntos

    @property
    def penalizacion(self) -> int:
        """Devuelve los puntos que se restan si caduca este pedido."""
        return self.__penalizacion

    @property
    def tiempo_restante(self) -> int:
        """Devuelve los fotogramas restantes para completar el pedido."""
        return self.__tiempo_restante

    def update(self):
        """Descuenta un fotograma del tiempo de espera del pedido."""
        if self.__tiempo_restante>0:
            self.__tiempo_restante-=1

    def esta_caducado(self) -> bool:
        """Devuelve True si al pedido se le ha agotado el tiempo."""
        return self.__tiempo_restante<=0

    def dibujar(self, x: int, y: int):
        """Dibuja la tarjeta de comanda con imagen del plato, tiempo y nombre completo."""
        pyxel.rect(x, y, ANCHO_COMANDA, ALTO_COMANDA, 1)
        pyxel.rectb(x, y, ANCHO_COMANDA, ALTO_COMANDA, 7)

        # Icono del plato terminado en la esquina superior izquierda
        pyxel.blt(
            x+2,
            y+1,
            self.__imagen_plato[0],
            self.__imagen_plato[1],
            self.__imagen_plato[2],
            self.__imagen_plato[3],
            self.__imagen_plato[4],
            COLOR_TRANSPARENTE,
        )

        # Tiempo restante en segundos junto al icono del plato
        segundos=self.__tiempo_restante//FPS
        color_tiempo=8 if segundos<=UMBRAL_TIEMPO_CRITICO else 10
        pyxel.text(x+22, y+6, f"{segundos}s", color_tiempo)

        # Nombre completo del pedido en la mitad inferior de la tarjeta
        if self.__receta=="huevos_rotos":
            pyxel.text(x+4, y+17, "HUEVOS", 7)
            pyxel.text(x+4, y+23, "ROTOS", 7)
        else:
            pyxel.text(x+4, y+20, self.__nombre_mostrar, 7)