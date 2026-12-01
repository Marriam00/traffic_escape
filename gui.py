import math
import time
import pygame

import game
from level import CARS, ROWS, COLS
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.greedy import greedy
from algorithms.astar import astar
from algorithms.genetic import genetic

CELL = 46
BX, BY = 20, 70                 # top-left corner of the board
PANEL = 260
W = BX * 2 + COLS * CELL + PANEL
H = BY + ROWS * CELL + 20
SPEED = 900                     # pixels per second for a car leaving
STEP_DELAY = 0.35               # seconds between moves when an algorithm plays

BG = (248, 248, 245)
BAR = (232, 236, 248)
TEXT = (40, 40, 60)

# (lane colour, car colour)
PALETTE = [
    ((166, 222, 226), (66, 150, 230)),
    ((236, 184, 214), (226, 80, 160)),
    ((182, 228, 202), (110, 180, 40)),
    ((246, 212, 180), (240, 190, 40)),
    ((190, 190, 238), (210, 50, 50)),
    ((192, 196, 210), (90, 90, 110)),
]

ALGOS = [
    ("DFS", lambda: dfs(300000)),
    ("UCS", lambda: ucs(300000)),
    ("Greedy", lambda: greedy(300000)),
    ("A*", lambda: astar(300000)),
    ("Genetic", lambda: genetic()),
]


def center(cell):
    r, c = cell
    return (BX + c * CELL + CELL / 2, BY + r * CELL + CELL / 2)


def build_points(car):
    # polyline the car travels on: tail -> head -> path -> a bit past the edge
    tail, head = car["body"]
    pts = [center(tail), center(head)] + [center(p) for p in car["path"]]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    d = math.hypot(x2 - x1, y2 - y1) or 1
    pts.append((x2 + (x2 - x1) / d * CELL * 2, y2 + (y2 - y1) / d * CELL * 2))
    return pts


def position_at(pts, s):
    # (x, y, angle) at distance s along the polyline
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        seg = math.hypot(x2 - x1, y2 - y1)
        if s <= seg or i == len(pts) - 2:
            t = s / seg if seg else 0
            return (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t,
                    math.atan2(y2 - y1, x2 - x1))
        s -= seg


def total_length(pts):
    return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
               for i in range(len(pts) - 1))


def make_car_surface(color):
    length, width = int(CELL * 1.7), int(CELL * 0.62)
    surf = pygame.Surface((length, width), pygame.SRCALPHA)
    pygame.draw.rect(surf, color, (0, 0, length, width), border_radius=9)
    dark = tuple(max(0, v - 70) for v in color)
    pygame.draw.rect(surf, dark, (length * 0.55, 4, length * 0.2, width - 8), border_radius=4)
    pygame.draw.rect(surf, (255, 255, 255), (length - 8, 5, 4, 6))
    pygame.draw.rect(surf, (255, 255, 255), (length - 8, width - 11, 4, 6))
    return surf


def draw_heart(screen, x, y, size, filled):
    color = (220, 40, 50) if filled else (200, 200, 210)
    r = size // 4
    pygame.draw.circle(screen, color, (x - r, y), r)
    pygame.draw.circle(screen, color, (x + r, y), r)
    pygame.draw.polygon(screen, color, [(x - 2 * r, y + 2), (x + 2 * r, y + 2), (x, y + 3 * r + 2)])


class Game:
    def __init__(self):
        self.names = sorted(CARS)
        self.points = {n: build_points(CARS[n]) for n in self.names}
        self.owner = {}
        for n in self.names:
            for cell in CARS[n]["body"]:
                self.owner[cell] = n
        self.colors = {n: PALETTE[i % len(PALETTE)] for i, n in enumerate(self.names)}
        self.surfaces = {n: make_car_surface(self.colors[n][1]) for n in self.names}
        self.reset()

    def reset(self):
        game.set_level(CARS)
        self.remaining = set(self.names)
        self.hearts = game.START_HEARTS
        self.moving = {}        # car -> distance travelled while leaving
        self.flash = {}         # car -> time of the wrong press
        self.queue = []         # moves an algorithm still has to play
        self.next_move = 0
        self.stats = None

    def over(self):
        return self.hearts == 0 or not self.remaining

    def press(self, car):
        if car not in self.remaining or self.over():
            return
        if game.can_exit(car, self.remaining):
            self.remaining.discard(car)
            self.moving[car] = CELL / 2
        else:
            self.hearts -= 1
            self.flash[car] = time.time()

    def click(self, pos):
        if self.queue:
            return              # an algorithm is playing
        c = (pos[0] - BX) // CELL
        r = (pos[1] - BY) // CELL
        car = self.owner.get((r, c))
        if car:
            self.press(car)

    def run_algorithm(self, name, func, screen, fonts):
        self.reset()
        self.stats = (name, "running...", "", "")
        self.draw(screen, fonts)
        pygame.display.flip()
        path, nodes, elapsed = func()
        if path is None:
            self.stats = (name, "no solution", nodes, elapsed)
        else:
            self.stats = (name, len(path), nodes, elapsed)
            self.queue = list(path)
            self.next_move = time.time() + 0.5

    def update(self, dt):
        for car in list(self.moving):
            self.moving[car] += SPEED * dt
            if self.moving[car] > total_length(self.points[car]) + CELL:
                del self.moving[car]
        if self.queue and time.time() >= self.next_move:
            self.press(self.queue.pop(0))
            self.next_move = time.time() + STEP_DELAY
        if self.over():
            self.queue = []

    # ---------- drawing ----------

    def draw_car(self, screen, car, s, outline=None):
        x, y, angle = position_at(self.points[car], s)
        img = pygame.transform.rotate(self.surfaces[car], -math.degrees(angle))
        screen.blit(img, img.get_rect(center=(x, y)))
        if outline:
            pygame.draw.circle(screen, outline, (int(x), int(y)), int(CELL * 0.55), 3)

    def draw(self, screen, fonts):
        screen.fill(BG)
        # top bar
        pygame.draw.rect(screen, BAR, (BX, 8, COLS * CELL, 50), border_radius=14)
        screen.blit(fonts["big"].render("LVL 1", True, (60, 80, 200)), (BX + 14, 16))
        for i in range(game.START_HEARTS):
            draw_heart(screen, BX + 150 + i * 34, 28, 28, i < self.hearts)

        # board background; everything below is clipped to it
        board = pygame.Rect(BX, BY, COLS * CELL, ROWS * CELL)
        pygame.draw.rect(screen, (255, 255, 255), board, border_radius=12)
        screen.set_clip(board)

        # lanes of the cars that are still on the board
        for n in self.names:
            if n in self.remaining:
                pts = self.points[n][1:]
                pygame.draw.lines(screen, self.colors[n][0], False, pts, int(CELL * 0.5))
                for p in pts:
                    pygame.draw.circle(screen, self.colors[n][0], (int(p[0]), int(p[1])), int(CELL * 0.25))

        # cars
        for n in self.names:
            if n in self.remaining:
                hit = time.time() - self.flash.get(n, 0) < 0.3
                self.draw_car(screen, n, CELL / 2, (255, 0, 0) if hit else None)
        for n, s in self.moving.items():
            self.draw_car(screen, n, s)

        screen.set_clip(None)
        self.draw_panel(screen, fonts)

        if self.hearts == 0:
            self.banner(screen, fonts, "GAME OVER", (200, 40, 40))
        elif not self.remaining and not self.moving:
            self.banner(screen, fonts, "LEVEL COMPLETE!", (40, 160, 70))

    def banner(self, screen, fonts, text, color):
        label = fonts["big"].render(text, True, (255, 255, 255))
        box = label.get_rect(center=(BX + COLS * CELL // 2, H // 2)).inflate(40, 24)
        pygame.draw.rect(screen, color, box, border_radius=14)
        screen.blit(label, label.get_rect(center=box.center))

    def buttons(self):
        x0 = BX * 2 + COLS * CELL - 10
        rects = []
        for i, (name, _) in enumerate(ALGOS):
            rects.append((name, pygame.Rect(x0, 70 + i * 54, PANEL - 20, 44)))
        rects.append(("Reset", pygame.Rect(x0, 70 + len(ALGOS) * 54 + 10, PANEL - 20, 44)))
        return rects

    def draw_panel(self, screen, fonts):
        x0 = BX * 2 + COLS * CELL - 10
        screen.blit(fonts["mid"].render("Solve with:", True, TEXT), (x0, 30))
        for name, rect in self.buttons():
            color = (225, 90, 90) if name == "Reset" else (90, 120, 220)
            pygame.draw.rect(screen, color, rect, border_radius=10)
            label = fonts["mid"].render(name, True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=rect.center))
        y = 70 + (len(ALGOS) + 1) * 54 + 40
        screen.blit(fonts["small"].render("Cars left: %d" % len(self.remaining), True, TEXT), (x0, y))
        if self.stats:
            name, moves, nodes, elapsed = self.stats
            lines = ["Algorithm: %s" % name, "Moves: %s" % moves]
            if nodes != "":
                lines.append("Nodes: %s" % nodes)
                lines.append("Time: %.4f s" % elapsed)
            for i, line in enumerate(lines):
                screen.blit(fonts["small"].render(line, True, TEXT), (x0, y + 34 + i * 26))


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Traffic Escape")
    fonts = {
        "big": pygame.font.SysFont("arial", 30, bold=True),
        "mid": pygame.font.SysFont("arial", 22, bold=True),
        "small": pygame.font.SysFont("arial", 19),
    }
    g = Game()
    clock = pygame.time.Clock()
    running = True
    while running:
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                handled = False
                for i, (name, rect) in enumerate(g.buttons()):
                    if rect.collidepoint(event.pos):
                        handled = True
                        if name == "Reset":
                            g.reset()
                        else:
                            g.run_algorithm(name, ALGOS[i][1], screen, fonts)
                if not handled:
                    g.click(event.pos)
        g.update(dt)
        g.draw(screen, fonts)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()