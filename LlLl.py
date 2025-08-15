import pygame
import sys
import random

# Inicializar pygame
pygame.init()

# Pantalla
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("💌 Carta para ti 💌")

# Colores
ROSA = (255, 182, 193)
BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)
GRIS = (200, 200, 200)

# Fuente
fuente_titulo = pygame.font.SysFont("Arial", 50, bold=True)
fuente_texto = pygame.font.SysFont("Arial", 30, bold=True)

# Función para crear corazones
def crear_corazon(tamaño):
    superficie = pygame.Surface((tamaño, tamaño), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, ROJO, [
        (tamaño//2, tamaño), 
        (0, tamaño//3), 
        (tamaño//3, 0), 
        (tamaño//2, tamaño//3), 
        (2*tamaño//3, 0), 
        (tamaño, tamaño//3)
    ])
    pygame.draw.circle(superficie, ROJO, (tamaño//3, tamaño//3), tamaño//3)
    pygame.draw.circle(superficie, ROJO, (2*tamaño//3, tamaño//3), tamaño//3)
    return superficie

# Corazones flotando
corazones = []
for _ in range(25):
    corazones.append([random.randint(0, ANCHO), random.randint(0, ALTO), random.randint(10, 25)])

# Estado de la carta
carta_abierta = False

# Bucle principal
reloj = pygame.time.Clock()
while True:
    pantalla.fill(ROSA)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.MOUSEBUTTONDOWN:
            carta_abierta = True  # Al hacer clic, se abre la carta

    # Corazones flotando
    for c in corazones:
        pantalla.blit(crear_corazon(c[2]), (c[0], c[1]))
        c[1] += 0.5
        if c[1] > ALTO:
            c[0] = random.randint(0, ANCHO)
            c[1] = random.randint(-50, 0)

    if not carta_abierta:
        # Sobre cerrado
        pygame.draw.rect(pantalla, GRIS, (250, 200, 300, 200))
        pygame.draw.polygon(pantalla, ROJO, [(250, 200), (400, 320), (550, 200)])
        pygame.draw.polygon(pantalla, GRIS, [(250, 400), (400, 280), (550, 400)])
        texto = fuente_titulo.render("Haz clic para abrir", True, BLANCO)
        pantalla.blit(texto, (ANCHO//2 - texto.get_width()//2, 450))
    else:
        # Carta abierta con mensaje
        pygame.draw.rect(pantalla, BLANCO, (150, 150, 500, 300))
        pygame.draw.rect(pantalla, ROJO, (150, 150, 500, 300), 5)
        titulo = fuente_titulo.render("Para ti ❤️", True, ROJO)
        pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 170))

        mensaje = [
           "Eres el mejor regalo de mi vida",
            "No quiero a nadie que no seas tu",
            "A x L <3",
            "Te amo con todo mi corazón 💖"
        ]
        for i, linea in enumerate(mensaje):
            texto = fuente_texto.render(linea, True, ROJO)
            pantalla.blit(texto, (ANCHO//2 - texto.get_width()//2, 230 + i*50))

    pygame.display.flip()
    reloj.tick(60)
