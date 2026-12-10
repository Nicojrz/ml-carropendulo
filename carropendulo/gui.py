# Ventana de pygame: carro, palo, fantasmas, textos y controles
import math

import pygame

import config

GROUND_Y = config.HEIGHT - 120
POLE_PX = 1.0 * config.SCALE   # el palo de CartPole mide 1 m
HELP = "+/- velocidad   espacio: ocultar/mostrar   Esc: salir"


class Window:
    # Abre la ventana y prepara fuente, reloj y controles
    def __init__(self, title):
        pygame.init()
        pygame.display.set_caption(title)
        self.screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
        self.font = pygame.font.SysFont(None, 30)
        self.clock = pygame.time.Clock()
        self.speed = 4
        self.render = True
        self.show_info = True
        self.nudge = 0

    # Lee teclado y cierre; devuelve False si hay que salir
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    self.speed = min(self.speed * 2, 128)
                if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    self.speed = max(self.speed // 2, 1)
                if event.key == pygame.K_SPACE:
                    self.render = not self.render
                if event.key == pygame.K_v:
                    self.show_info = not self.show_info
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    self.nudge = -1 if event.key == pygame.K_LEFT else 1
        return True

    # Convierte la posición del carro en metros a píxeles
    def to_px(self, x):
        return config.WIDTH / 2 + x * config.SCALE

    # Limpia la pantalla y dibuja la pista con sus límites
    def begin_frame(self):
        self.screen.fill(config.BG)
        pygame.draw.line(self.screen, config.TEXT, (0, GROUND_Y + 15), (config.WIDTH, GROUND_Y + 15), 2)
        for limit in (-2.4, 2.4):
            x = self.to_px(limit)
            pygame.draw.line(self.screen, config.POLE, (x, GROUND_Y - 20), (x, GROUND_Y + 30), 3)

    # Dibuja carro y palo con la transparencia indicada (fantasma si alpha < 255)
    def draw_cart(self, state, alpha=255):
        layer = pygame.Surface((config.WIDTH, config.HEIGHT), pygame.SRCALPHA)
        x, theta = self.to_px(state[0]), state[2]
        top = (x + POLE_PX * math.sin(theta), GROUND_Y - POLE_PX * math.cos(theta))
        pygame.draw.rect(layer, (*config.CART, alpha), (x - 30, GROUND_Y - 15, 60, 30))
        pygame.draw.line(layer, (*config.POLE, alpha), (x, GROUND_Y), top, 8)
        self.screen.blit(layer, (0, 0))

    # Dibuja una flecha horizontal desde x hacia el lado indicado (-1 o 1)
    def draw_arrow(self, x, y, sign, color):
        start, tip = x + sign * 35, x + sign * 85
        pygame.draw.line(self.screen, color, (start, y), (tip, y), 6)
        pygame.draw.polygon(self.screen, color, [(tip + sign * 12, y), (tip, y - 10), (tip, y + 10)])

    # Dibuja una flecha junto al carro hacia donde empuja la acción
    def draw_force(self, state, action):
        self.draw_arrow(self.to_px(state[0]), GROUND_Y, 1 if action == 1 else -1, config.FORCE)

    # Dibuja una flecha en la punta del palo hacia donde fue el empujón
    def draw_nudge(self, state, direction):
        x = self.to_px(state[0]) + POLE_PX * math.sin(state[2])
        self.draw_arrow(x - direction * 120, GROUND_Y - POLE_PX * math.cos(state[2]), direction, config.POLE)

    # Escribe líneas de texto a partir de la columna x
    def draw_text(self, lines, x=15):
        for i, line in enumerate(lines):
            self.screen.blit(self.font.render(line, True, config.TEXT), (x, 15 + i * 30))

    # Muestra el cuadro y espera para mantener los FPS
    def end_frame(self):
        pygame.display.flip()
        self.clock.tick(config.FPS)

    # Reproduce la mejor trayectoria de una generación junto a sus fantasmas
    def replay(self, trajectory, ghosts, gen, avg):
        info = [HELP, f"Generación {gen}   promedio {avg:.0f} pasos   fantasmas {len(ghosts)}"]
        t = 0
        while t < len(trajectory):
            if not self.handle_events():
                return False
            if not self.render:
                break
            self.begin_frame()
            for i, ghost in enumerate(ghosts):
                self.draw_cart(ghost[min(t, len(ghost) - 1)], 30 + 90 * (i + 1) // len(ghosts))
            self.draw_cart(trajectory[t])
            self.draw_text(info + [f"Tiempo {t * config.DT:.1f} s   velocidad x{self.speed}"])
            self.end_frame()
            t += self.speed
        if not self.render:
            self.begin_frame()
            self.draw_text(info + ["Entrenando a máxima velocidad (espacio para ver)"])
            pygame.display.flip()
        return True
