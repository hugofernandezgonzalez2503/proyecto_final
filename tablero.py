import pyxel
import random
from chef import Chef
from estacion import Estacion
from cajon import Cajon
from tabla_de_cortar import TablaDeCortar
from batidora import Batidora
from sarten import Sarten
from fuente_platos import FuentePlatos
from mostrador import Mostrador
from basura import CuboBasura
from pedido import Pedido, RECETAS_CONFIG

# Constantes del escenario, tiempos y reglas del servicio
ANCHO_PANTALLA=192
ALTO_PANTALLA=176
ALTO_COMANDAS=32
TAM_CASILLA=16
FILAS=9
COLUMNAS=12
FPS=30
TIEMPO_SERVICIO=180*FPS
RETRASO_PRIMER_PEDIDO=3*FPS
MAX_PEDIDOS_ACTIVOS=3
MAX_FALLOS=3
PEDIDOS_BASE_NIVEL_1=3
PAUSA_FIN_NIVEL=4*FPS
COLOR_TRANSPARENTE=2
Y_ENCIMERA_ARRIBA=48
Y_BARRA_ARRIBA=80
Y_BARRA_ABAJO=112
Y_ENCIMERA_ABAJO=144
FILA_ENCIMERA_ARRIBA=0
FILA_BARRA_CENTRAL=4
FILA_ENCIMERA_ABAJO=8
RECETAS_DISPONIBLES=("gazpacho", "tortilla", "huevos_rotos")

# Sprites (banco, u, v, ancho, alto) de platos, recetas e ingredientes
IMG_PLATO_VACIO=(0, 0, 48, 16, 16)
IMG_GAZPACHO=(0, 16, 48, 16, 16)
IMG_TRITURADO=(0, 80, 48, 16, 16)
IMG_TORTILLA=(0, 32, 48, 16, 16)
IMG_HUEVOS_ROTOS=(0, 48, 48, 16, 16)
IMG_QUEMADO=(0, 64, 48, 16, 16)

IMG_TOMATE_ENTERO=(0, 0, 16, 16, 16)
IMG_TOMATE_CORTADO=(0, 0, 32, 16, 16)
IMG_PATATA_ENTERA=(0, 16, 16, 16, 16)
IMG_PATATA_CORTADA=(0, 16, 32, 16, 16)
IMG_CEBOLLA_ENTERA=(0, 32, 16, 16, 16)
IMG_CEBOLLA_CORTADA=(0, 32, 32, 16, 16)
IMG_CHORIZO_ENTERO=(0, 48, 16, 16, 16)
IMG_CHORIZO_CORTADO=(0, 48, 32, 16, 16)
IMG_HUEVO_ENTERO=(0, 64, 16, 16, 16)

# Sprites (banco, u, v, ancho, alto) de las 3 imágenes de estrellas (1, 2 y 3 estrellas)
# Ajusta (u, v, ancho, alto) a las coordenadas y tamaño exactos de tus 3 imágenes en resources.pyxres
IMG_1_ESTRELLA=(0, 48, 96, 16, 16)
IMG_2_ESTRELLAS=(0, 64, 96, 16, 16)
IMG_3_ESTRELLAS=(0, 80, 96, 16, 16)

# Coordenadas (u, v) de cada casilla fija del mapa en resources.pyxres
SPRITES_CASILLAS={
    "CEB": (32, 16),
    "HUE": (64, 16),
    "CHO": (48, 16),
    "TOM": (0, 16),
    "PAT": (16, 16),
    "TAB": (0, 64),
    "BAT": (16, 64),
    "SAR": (32, 64),
    "PLA": (48, 64),
    "ENT": (64, 80),
    "ENC": (16, 80),
    "PAR": (32, 80),
    "PAS": (48, 80),
    "BAS": (16, 96),
    "SUE": (32, 96),
}

# Distribución fija de la cocina (9 filas x 12 columnas) según Figura 1
MAPA_COCINA=[
    ["CEB", "HUE", "CHO", "ENC", "TAB", "ENC", "BAT", "ENC", "ENC", "ENC", "ENC", "ENT"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["PAR", "PAS", "PAR", "PAS", "PAR", "BAS", "PAR", "PAS", "PAR", "PAR", "PAS", "PAR"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE", "SUE"],
    ["TOM", "PAT", "ENC", "ENC", "ENC", "TAB", "ENC", "SAR", "ENC", "PLA", "ENC", "ENC"],
]


class Tablero:
    """Clase principal que gestiona la cocina, los chefs, los pedidos y los niveles."""

    def __init__(self, ancho: int, alto: int):
        """Inicializa la pantalla, carga la cocina, crea los chefs y lanza Pyxel.

        :param ancho: ancho de la ventana en píxeles (192)
        :param alto: alto de la ventana en píxeles (176)
        """
        self.ancho=ancho
        self.alto=alto

        # Copia de la distribución de la cocina en una lista anidada
        self.__mapa=[]
        for fila in range(FILAS):
            fila_actual=[]
            for col in range(COLUMNAS):
                fila_actual.append(MAPA_COCINA[fila][col])
            self.__mapa.append(fila_actual)

        # Estado de puntuación, puntos máximos, estrellas, fallos, nivel y reloj
        self.__puntos=0
        self.__puntos_maximos=0
        self.__estrellas=1
        self.__fallos=0
        self.__nivel=1
        self.__tiempo_restante=TIEMPO_SERVICIO
        self.__game_over=False
        self.__pausa_nivel=0

        # Cola de pedidos activos y control de generación por nivel
        self.__pedidos_activos=[]
        self.__pedidos_generados=0
        self.__pedidos_totales_nivel=PEDIDOS_BASE_NIVEL_1+self.__nivel
        self.__intervalo_pedidos=(TIEMPO_SERVICIO-RETRASO_PRIMER_PEDIDO)//self.__pedidos_totales_nivel

        # Creación de los dos chefs en el centro de sus respectivas zonas
        self.__chef1=Chef(self.ancho//2, 64, 0, 0, None, False)
        self.__chef2=Chef(self.ancho//2, 128, 0, 112, None, False)

        # Matriz 9x12 con los objetos de cada estación interactiva
        self.__estaciones=[]
        self.__crear_estaciones()

        pyxel.init(self.ancho, self.alto, title="Service Rush", display_scale=4)
        pyxel.load("assets/resources.pyxres")
        pyxel.run(self.update, self.draw)

    @property
    def ancho(self) -> int:
        """Devuelve el ancho de la ventana en píxeles."""
        return self.__ancho

    @ancho.setter
    def ancho(self, ancho: int):
        if not isinstance(ancho, int):
            raise TypeError("El ancho tiene que ser un entero")
        if ancho<1:
            raise ValueError("El ancho tiene que ser mayor que 0")
        self.__ancho=ancho

    @property
    def alto(self) -> int:
        """Devuelve el alto de la ventana en píxeles."""
        return self.__alto

    @alto.setter
    def alto(self, alto: int):
        if not isinstance(alto, int):
            raise TypeError("El alto tiene que ser un entero")
        if alto<1:
            raise ValueError("El alto tiene que ser positivo")
        self.__alto=alto

    @property
    def puntos(self) -> int:
        """Devuelve la puntuación actual."""
        return self.__puntos

    @property
    def fallos(self) -> int:
        """Devuelve el contador de fallos acumulados."""
        return self.__fallos

    @property
    def nivel(self) -> int:
        """Devuelve el nivel actual."""
        return self.__nivel

    @property
    def tiempo_restante(self) -> int:
        """Devuelve los fotogramas restantes del servicio actual."""
        return self.__tiempo_restante

    def __crear_estaciones(self):
        """Crea la matriz de objetos de estación a partir de la matriz del mapa."""
        self.__estaciones=[]
        for fila in range(FILAS):
            fila_estaciones=[]
            for col in range(COLUMNAS):
                codigo=self.__mapa[fila][col]
                x=col*TAM_CASILLA
                y=ALTO_COMANDAS+fila*TAM_CASILLA
                fila_estaciones.append(self.__instanciar_casilla(codigo, x, y))
            self.__estaciones.append(fila_estaciones)

    def __instanciar_casilla(self, codigo: str, x: int, y: int):
        """Devuelve el objeto de estación correspondiente a un código del mapa."""
        u, v=SPRITES_CASILLAS[codigo]
        img=(0, u, v, TAM_CASILLA, TAM_CASILLA)

        if codigo=="TOM":
            return Cajon(x, y, img, "tomate", True, IMG_TOMATE_ENTERO, IMG_TOMATE_CORTADO)
        if codigo=="PAT":
            return Cajon(x, y, img, "patata", True, IMG_PATATA_ENTERA, IMG_PATATA_CORTADA)
        if codigo=="CEB":
            return Cajon(x, y, img, "cebolla", True, IMG_CEBOLLA_ENTERA, IMG_CEBOLLA_CORTADA)
        if codigo=="CHO":
            return Cajon(x, y, img, "chorizo", True, IMG_CHORIZO_ENTERO, IMG_CHORIZO_CORTADO)
        if codigo=="HUE":
            return Cajon(x, y, img, "huevo", False, IMG_HUEVO_ENTERO, None)
        if codigo=="TAB":
            return TablaDeCortar(x, y, img)
        if codigo=="BAT":
            return Batidora(x, y, img, IMG_GAZPACHO, IMG_TRITURADO)
        if codigo=="SAR":
            return Sarten(x, y, img, IMG_TORTILLA, IMG_HUEVOS_ROTOS, IMG_QUEMADO)
        if codigo=="PLA":
            return FuentePlatos(x, y, img, IMG_PLATO_VACIO)
        if codigo=="ENT":
            return Mostrador(x, y, img)
        if codigo=="BAS":
            return CuboBasura(x, y, img)
        if codigo in ("ENC", "PAS"):
            return Estacion(x, y, img)
        return None

    def __iniciar_siguiente_nivel(self):
        """Limpia la cocina y empieza el siguiente nivel manteniendo puntos y fallos."""
        self.__nivel+=1
        self.__tiempo_restante=TIEMPO_SERVICIO
        self.__pedidos_activos=[]
        self.__pedidos_generados=0
        self.__pedidos_totales_nivel=PEDIDOS_BASE_NIVEL_1+self.__nivel
        self.__intervalo_pedidos=(TIEMPO_SERVICIO-RETRASO_PRIMER_PEDIDO)//self.__pedidos_totales_nivel

        self.__chef1=Chef(self.ancho//2, 64, 0, 0, None, False)
        self.__chef2=Chef(self.ancho//2, 128, 0, 112, None, False)
        self.__crear_estaciones()

    def __mover_chefs(self):
        """Gestiona el movimiento de ambos chefs y sus teclas de acción E y -."""
        # Movimiento del Chef 1 (WASD, permitiendo diagonal)
        if pyxel.btn(pyxel.KEY_A):
            self.__chef1.mover("izquierda", self.ancho, self.alto)
        elif pyxel.btn(pyxel.KEY_D):
            self.__chef1.mover("derecha", self.ancho, self.alto)
        if pyxel.btn(pyxel.KEY_W):
            self.__chef1.mover("arriba", self.ancho, self.alto)
        elif pyxel.btn(pyxel.KEY_S):
            self.__chef1.mover("abajo", self.ancho, self.alto)

        # Movimiento del Chef 2 (Flechas, permitiendo diagonal)
        if pyxel.btn(pyxel.KEY_LEFT):
            self.__chef2.mover("izquierda", self.ancho, self.alto)
        elif pyxel.btn(pyxel.KEY_RIGHT):
            self.__chef2.mover("derecha", self.ancho, self.alto)
        if pyxel.btn(pyxel.KEY_UP):
            self.__chef2.mover("arriba", self.ancho, self.alto)
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.__chef2.mover("abajo", self.ancho, self.alto)

        # Teclas de acción: E para Chef 1 y - para Chef 2
        if pyxel.btnp(pyxel.KEY_E):
            self.__accion_chef(self.__chef1)
        if pyxel.btnp(pyxel.KEY_MINUS) or pyxel.btnp(pyxel.KEY_KP_MINUS) or pyxel.btnp(pyxel.KEY_SLASH):
            self.__accion_chef(self.__chef2)

    def __accion_chef(self, chef):
        """Ejecuta la interacción del chef con la estación que tiene delante."""
        centro_x=chef.x+TAM_CASILLA//2
        centro_y=chef.y+TAM_CASILLA//2
        col=centro_x//TAM_CASILLA
        fila=(centro_y-ALTO_COMANDAS)//TAM_CASILLA

        if chef.direccion=="arriba":
            fila-=1
        elif chef.direccion=="abajo":
            fila+=1
        elif chef.direccion=="izquierda":
            col-=1
        elif chef.direccion=="derecha":
            col+=1

        if 0<=fila<FILAS and 0<=col<COLUMNAS:
            estacion=self.__estaciones[fila][col]
        else:
            estacion=None

        # Si está pegado a encimera o barra central, detecta también esa casilla frontal
        if estacion is None:
            col_actual=centro_x//TAM_CASILLA
            if chef.y==Y_ENCIMERA_ARRIBA:
                estacion=self.__estaciones[FILA_ENCIMERA_ARRIBA][col_actual]
            elif chef.y==Y_BARRA_ARRIBA or chef.y==Y_BARRA_ABAJO:
                estacion=self.__estaciones[FILA_BARRA_CENTRAL][col_actual]
            elif chef.y==Y_ENCIMERA_ABAJO:
                estacion=self.__estaciones[FILA_ENCIMERA_ABAJO][col_actual]

        if isinstance(estacion, Mostrador):
            estacion.interactuar(chef, self)
        elif estacion is not None:
            estacion.interactuar(chef)

    def __actualizar_pedidos(self):
        """Genera nuevos pedidos del nivel y actualiza los tiempos de las comandas."""
        transcurridos=TIEMPO_SERVICIO-self.__tiempo_restante
        objetivo_tiempo=RETRASO_PRIMER_PEDIDO+self.__pedidos_generados*self.__intervalo_pedidos

        if (self.__pedidos_generados<self.__pedidos_totales_nivel and len(self.__pedidos_activos)<MAX_PEDIDOS_ACTIVOS and transcurridos>=objetivo_tiempo):
            receta_azar=RECETAS_DISPONIBLES[random.randint(0, len(RECETAS_DISPONIBLES)-1)]
            nuevo_pedido=Pedido(receta_azar)
            self.__pedidos_activos.append(nuevo_pedido)
            self.__puntos_maximos+=nuevo_pedido.puntos
            self.__pedidos_generados+=1

        pendientes=[]
        for pedido in self.__pedidos_activos:
            pedido.update()
            if pedido.esta_caducado():
                self.__puntos=self.__puntos-pedido.penalizacion
                if self.__puntos<0:
                    self.__puntos=0
                self.__fallos+=1
                if self.__fallos>=MAX_FALLOS:
                    self.__game_over=True
            else:
                pendientes.append(pedido)
        self.__pedidos_activos=pendientes

    def entregar_pedido(self, receta_entregada):
        """Valida un plato entregado en el mostrador frente a los pedidos activos.

        :param receta_entregada: nombre de la receta del plato entregado o None
        """
        if receta_entregada is not None:
            encontrado=False
            restantes=[]
            for pedido in self.__pedidos_activos:
                if not encontrado and pedido.receta==receta_entregada:
                    self.__puntos+=pedido.puntos
                    encontrado=True
                else:
                    restantes.append(pedido)
            if encontrado:
                self.__pedidos_activos=restantes
                return

        self.__fallos+=1
        if self.__fallos>=MAX_FALLOS:
            self.__game_over=True

    def __calcular_estrellas(self):
        """Calcula las estrellas obtenidas (1, 2 o 3) según los puntos frente al máximo."""
        if self.__puntos_maximos<=0 or self.__puntos<self.__puntos_maximos/3:
            self.__estrellas=1
        elif self.__puntos<self.__puntos_maximos:
            self.__estrellas=2
        else:
            self.__estrellas=3

    def update(self):
        """Actualiza la lógica completa del servicio en cada fotograma."""
        if pyxel.btn(pyxel.KEY_ESCAPE):
            pyxel.quit()

        if self.__game_over:
            self.__calcular_estrellas()
            return

        if self.__pausa_nivel>0:
            self.__pausa_nivel-=1
            if self.__pausa_nivel==0:
                self.__iniciar_siguiente_nivel()
            return

        self.__mover_chefs()
        self.__actualizar_pedidos()

        if self.__tiempo_restante>0:
            self.__tiempo_restante-=1
        else:
            self.__calcular_estrellas()
            self.__pausa_nivel=PAUSA_FIN_NIVEL

    def __dibujar_comandas(self):
        """Dibuja las comandas activas, puntuación, fallos, nivel y reloj."""
        for i in range(len(self.__pedidos_activos)):
            self.__pedidos_activos[i].dibujar(1+i*44, 1)

        segundos=self.__tiempo_restante//FPS
        pyxel.text(135, 2, f"PTS:{self.__puntos}", 7)
        pyxel.text(135, 10, f"ERR:{self.__fallos}/{MAX_FALLOS}", 8)
        pyxel.text(135, 18, f"TMP:{segundos}s", 10)
        pyxel.text(135, 25, f"NVL:{self.__nivel}", 11)

    def __dibujar_imagen_estrellas(self, y: int):
        """Dibuja la imagen correspondiente a 1, 2 o 3 estrellas centrada en pantalla."""
        if self.__estrellas==1:
            img=IMG_1_ESTRELLA
        elif self.__estrellas==2:
            img=IMG_2_ESTRELLAS
        else:
            img=IMG_3_ESTRELLAS

        x=(ANCHO_PANTALLA-img[3])//2
        pyxel.blt(x, y, img[0], img[1], img[2], img[3], img[4], COLOR_TRANSPARENTE)

    def __dibujar_mensajes_estado(self):
        """Dibuja los carteles de Game Over o fin de nivel con puntuación y estrellas."""
        if self.__game_over:
            pyxel.rect(36, 62, 120, 56, 0)
            pyxel.rectb(36, 62, 120, 56, 8)
            pyxel.text(78, 68, "GAME OVER", 8)
            pyxel.text(60, 78, f"PUNTOS: {self.__puntos}/{self.__puntos_maximos}", 7)
            self.__dibujar_imagen_estrellas(92)
        elif self.__pausa_nivel>0:
            pyxel.rect(34, 62, 124, 56, 0)
            pyxel.rectb(34, 62, 124, 56, 10)
            pyxel.text(56, 68, f"NIVEL {self.__nivel} COMPLETADO", 10)
            pyxel.text(60, 78, f"PUNTOS: {self.__puntos}/{self.__puntos_maximos}", 7)
            self.__dibujar_imagen_estrellas(92)

    def draw(self):
        """Dibuja el tablero de comandas, la cocina, los chefs y mensajes de estado."""
        pyxel.cls(0)
        self.__dibujar_comandas()

        for fila in range(FILAS):
            for col in range(COLUMNAS):
                estacion=self.__estaciones[fila][col]
                if estacion is not None:
                    estacion.dibujar()
                else:
                    codigo=self.__mapa[fila][col]
                    u, v=SPRITES_CASILLAS[codigo]
                    x=col*TAM_CASILLA
                    y=ALTO_COMANDAS+fila*TAM_CASILLA
                    pyxel.blt(x, y, 0, u, v, TAM_CASILLA, TAM_CASILLA, COLOR_TRANSPARENTE)

        self.__chef1.dibujar()
        self.__chef2.dibujar()
        self.__dibujar_mensajes_estado()