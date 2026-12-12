import pyxel
import random
from chef import Chef

# Constantes del escenario y el servicio (Sprint 1)
ANCHO_PANTALLA=192
ALTO_PANTALLA=176
ALTO_COMANDAS=32
TAM_CASILLA=16
FILAS=9
COLUMNAS=12
TIEMPO_SERVICIO=5400

#Pedidos y sus constantes

# Coordenadas (u, v)
SPRITES_CASILLAS={
    "CEB": (32, 16),    # Cajón cebolla
    "HUE": (64, 16),   # Cajón huevo
    "CHO": (48, 16),   # Cajón chorizo
    "TOM": (0, 16),   # Cajón tomate
    "PAT": (16, 16),   # Cajón patata
    "TAB": (0, 64),  # Tabla de cortar
    "BAT": (16, 64),   # Batidora
    "SAR": (32, 64),  # Sartén
    "PLA": (48, 64),  # Pila de platos
    "ENT": (64, 80),   # Mostrador de entrega
    "ENC": (16, 80),  # Encimera libre
    "PAR": (32, 80),  # Pared barra central
    "PAS": (48, 80),  # Superficie de paso
    "BAS": (16, 96),  # Cubo de basura
    "SUE": (32, 96)   # Suelo
}

# Distribución fija de la cocina (9 filas x 12 columnas)
MAPA_COCINA=[
    ["CEB", "HUE", "CHO", "ENC", "TAB", "ENC", "BAT", "ENC", "ENC", "ENC", "ENC", "ENT"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["PAR", "PAS", "PAR", "PAS", "PAR", "BAS", "PAR", "PAS", "PAR", "PAR", "PAS", "PAR"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["TOM", "PAT", "ENC", "ENC", "ENC", "TAB", "ENC", "SAR", "ENC", "PLA", "ENC", "ENC"]
]


class Tablero:
    """ Clase que gestiona el tablero principal, la cocina, los chefs y el marcador """

    def __init__(self, ancho:int, alto:int):
        """ Inicializa la pantalla, carga el mapa en una matriz, crea los chefs y lanza Pyxel """
        self.ancho=ancho
        self.alto=alto

        # Copia profunda de la distribución del mapa en una lista anidada
        self.__mapa=[]
        for fila in range(FILAS):
            fila_actual=[]
            for col in range(COLUMNAS):
                fila_actual.append(MAPA_COCINA[fila][col])
            self.__mapa.append(fila_actual)

        # Atributos privados para el tablero de comandas y el estado del servicio
        self.__puntos=0
        self.__fallos=0
        self.__tiempo_restante=TIEMPO_SERVICIO
        #Diccionario con cada pedido posible: (Tienpo para hacer el pedido en fotogramas, los puntos que suma, los puntos que resta)
        self.__pedidos={"Gazpacho": (1440, 10, 5), "Tortilla de patatas": (1800, 12, 6), "Huevos rotos con chorizo": (1800, 12, 6)}

        # Creación de los dos chefs en sus posiciones iniciales
        self.chef1=Chef(self.ancho//2, 64, 0, 0, False, False)
        self.chef2=Chef(self.ancho//2, 128, 0, 112, False, False)

        pyxel.init(self.ancho, self.alto, title="Juego cocina", display_scale=4)
        pyxel.load("assets/resources.pyxres")
        pyxel.run(self.update, self.draw)

    @property
    def ancho(self)->int:
        """ Devuelve el ancho de la ventana """
        return self.__ancho
    @ancho.setter
    def ancho(self, ancho:int):
        """ Valida y asigna el ancho de la ventana """
        if not isinstance(ancho, int):
            raise TypeError("El ancho tiene que ser un entero")
        if ancho<1:
            raise ValueError("El ancho tiene que ser mayor que 0")
        self.__ancho=ancho

    @property
    def alto(self)->int:
        """ Devuelve el alto de la ventana """
        return self.__alto
    @alto.setter
    def alto(self, alto:int):
        """ Valida y asigna el alto de la ventana """
        if not isinstance(alto, int):
            raise TypeError("El alto tiene que ser un entero")
        if alto<1:
            raise ValueError("El alto tiene que ser positivo")
        self.__alto=alto

    @property
    def puntos(self)->int:
        """ Devuelve la puntuación actual (solo lectura) """
        return self.__puntos

    @property
    def fallos(self)->int:
        """ Devuelve los fallos acumulados (solo lectura) """
        return self.__fallos

    @property
    def tiempo_restante(self)->int:
        """ Devuelve los fotogramas restantes del servicio (solo lectura) """
        return self.__tiempo_restante

    def update(self):
        """ Actualiza el movimiento de ambos chefs y controla el cierre del juego """
        if pyxel.btn(pyxel.KEY_ESCAPE):
            pyxel.quit()

        # Movimiento del Chef 1 (WASD) con actualizacion de la imagen dependiendo de la letra que se pulse
        if pyxel.btn(pyxel.KEY_A):
            self.chef1.mover("izquierda", self.ancho, self.alto)
            if self.chef1.plato==True:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 80, 0, self.chef1.plato, True)
            elif self.chef1.plato==False:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 32, 0, self.chef1.plato, True)
        if pyxel.btn(pyxel.KEY_D):
            self.chef1.mover("derecha", self.ancho, self.alto)
            if self.chef1.plato==True:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 80, 0, self.chef1.plato, False)
            elif self.chef1.plato==False:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 32, 0, self.chef1.plato, False)
        if pyxel.btn(pyxel.KEY_W):
            self.chef1.mover("arriba", self.ancho, self.alto)
            if self.chef1.plato==True:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 64, 0, self.chef1.plato, False)
            elif self.chef1.plato==False:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 16, 0, self.chef1.plato, False)
        if pyxel.btn(pyxel.KEY_S):
            self.chef1.mover("abajo", self.ancho, self.alto)
            if self.chef1.plato==True:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 48, 0, self.chef1.plato, False)
            elif self.chef1.plato==False:
                self.chef1=Chef(self.chef1.x, self.chef1.y, 0, 0, self.chef1.plato, False)

        # Movimiento del Chef 2 (Flechas)
        if pyxel.btn(pyxel.KEY_LEFT):
            self.chef2.mover("izquierda", self.ancho, self.alto)
            if self.chef2.plato==True:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 80, 112, self.chef2.plato, True)
            elif self.chef2.plato==False:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 32, 112, self.chef2.plato, True)
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.chef2.mover("derecha", self.ancho, self.alto)
            if self.chef2.plato==True:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 80, 112, self.chef2.plato, False)
            elif self.chef2.plato==False:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 32, 112, self.chef2.plato, False)
        if pyxel.btn(pyxel.KEY_UP):
            self.chef2.mover("arriba", self.ancho, self.alto)
            if self.chef2.plato==True:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 64, 112, self.chef2.plato, False)
            elif self.chef2.plato==False:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 16, 112, self.chef2.plato, False)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.chef2.mover("abajo", self.ancho, self.alto)
            if self.chef2.plato==True:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 48, 112, self.chef2.plato, False)
            elif self.chef2.plato==False:
                self.chef2=Chef(self.chef2.x, self.chef2.y, 0, 112, self.chef2.plato, False)

        #Cuenta atras de 3 minutos
        if self.__tiempo_restante>0:
            self.__tiempo_restante-=1

    def draw(self):
        """ Dibuja el tablero de comandas superior, cada casilla de la cocina y los chefs """
        pyxel.cls(0)

        # Dibujo de los marcadores de puntuación, fallos y reloj (192x32 px)
        segundos=self.__tiempo_restante//30
        pyxel.text(135, 4, f"PTS:{self.__puntos}", 7)
        pyxel.text(135, 13, f"ERR:{self.__fallos}/3", 8)
        pyxel.text(135, 22, f"TMP:{segundos}s", 10)

        # Dibujo casilla a casilla leyendo la matriz de la cocina (desde y=32 hacia abajo)
        for fila in range(FILAS):
            for col in range(COLUMNAS):
                codigo=self.__mapa[fila][col]
                u, v=SPRITES_CASILLAS[codigo]
                x=col*TAM_CASILLA
                y=ALTO_COMANDAS+fila*TAM_CASILLA
                pyxel.blt(x, y, 0, u, v, TAM_CASILLA, TAM_CASILLA, 2)

        # Dibujo de los dos chefs
        pyxel.blt(self.chef1.x, self.chef1.y, *self.chef1.imagen)
        pyxel.blt(self.chef2.x, self.chef2.y, *self.chef2.imagen)