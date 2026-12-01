"""Harita verisi, geçilebilirlik, bon mantığı ve labirent çizimi."""

import math
import random

import pygame

from constants import (
    BACKGROUND,
    BOARD_HEIGHT,
    COLS,
    DOOR_COLOR,
    KEY_COLOR,
    PELLET_COLOR,
    POWER_COLOR,
    ROWS,
    TILE,
    WALL_DETAIL,
    WALL_EDGE,
    WALL_INNER,
    WALL_OUTER,
    WHITE,
    WIDTH,
)

MAP = [
    "#####################",
    "#....K....D....K....#",
    "#.###.###.#.###.###.#",
    "#O###.###.#.###.###O#",
    "#...................#",
    "#.###.###.#.###.###.#",
    "#...................#",
    "#.###.###...###.###.#",
    "#...................#",
    "#####.####.####.#####",
    "#####.####1234#.#####",
    "#####.####.####.#####",
    "#....P..............#",
    "#.###.###...###.###.#",
    "#...................#",
    "#.###.###.#.###.###.#",
    "#.###.###.#.###.###.#",
    "#.........D.........#",
    "#...................#",
    "#O###.###.#.###K###O#",
    "#####################",
]


class Board:
    """21x21 labirentın durumu ve çizimi."""

    def __init__(self, level=1):
        self.level = level
        self.grid = [list(row) for row in MAP]
        self.doors_open = False
        self.player_spawn = self._find("P") or (10, 12)
        self.ghost_spawns = [self._find(str(i)) or (10, 10) for i in range(1, 5)]
        for col, row in [self.player_spawn, *self.ghost_spawns]:
            self.grid[row][col] = "."
        self._stars = self._make_stars()
        self._static = self._build_static()

    def _find(self, symbol):
        for row in range(ROWS):
            for col in range(COLS):
                if MAP[row][col] == symbol:
                    return col, row
        return None

    def _make_stars(self):
        rng = random.Random(42 + self.level)
        return [
            (
                rng.randrange(WIDTH),
                rng.randrange(BOARD_HEIGHT),
                rng.choice((1, 1, 1, 2)),
                rng.randrange(120, 255),
            )
            for _ in range(90)
        ]

    def _build_static(self):
        surface = pygame.Surface((WIDTH, BOARD_HEIGHT))
        surface.fill(BACKGROUND)
        for x, y, size, alpha in self._stars:
            color = (*WHITE[:3], alpha)
            star = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(star, color, (size, size), size)
            surface.blit(star, (x - size, y - size))
        for row in range(ROWS):
            for col in range(COLS):
                if self.grid[row][col] == "#":
                    self._draw_wall(surface, col, row)
        return surface

    @staticmethod
    def _draw_wall(surface, col, row):
        x, y = col * TILE, row * TILE
        pygame.draw.rect(surface, WALL_OUTER, (x, y, TILE, TILE))
        pygame.draw.rect(
            surface,
            WALL_INNER,
            (x + 4, y + 4, TILE - 8, TILE - 8),
        )
        pygame.draw.rect(
            surface,
            WALL_EDGE,
            (x + 2, y + 2, TILE - 4, TILE - 4),
            width=2,
        )
        pygame.draw.circle(surface, WALL_DETAIL, (x + TILE // 2, y + TILE // 2), 2)

    def is_walkable(self, col, row):
        if not (0 <= col < COLS and 0 <= row < ROWS):
            return False
        cell = self.grid[row][col]
        if cell == "#":
            return False
        if cell == "D" and not self.doors_open:
            return False
        return True

    def consume(self, col, row):
        """Bonu yer; olay adını döndürür."""
        if not (0 <= col < COLS and 0 <= row < ROWS):
            return None
        cell = self.grid[row][col]
        if cell == ".":
            self.grid[row][col] = " "
            return "pellet"
        if cell == "O":
            self.grid[row][col] = " "
            return "power"
        if cell == "K":
            self.grid[row][col] = " "
            return "key"
        return None

    def remaining_pellets(self):
        return sum(row.count(".") + row.count("O") for row in self.grid)

    def open_doors(self):
        self.doors_open = True

    def draw(self, now):
        image = self._static.copy()
        pulse = 1.0 + 0.25 * math.sin(now / 180.0)
        for row in range(ROWS):
            for col in range(COLS):
                cell = self.grid[row][col]
                cx = col * TILE + TILE // 2
                cy = row * TILE + TILE // 2
                if cell == ".":
                    pygame.draw.circle(image, PELLET_COLOR, (cx, cy), 3)
                elif cell == "O":
                    pygame.draw.circle(image, POWER_COLOR, (cx, cy), int(7 * pulse))
                    pygame.draw.circle(image, POWER_COLOR, (cx, cy), int(10 * pulse), width=1)
                elif cell == "K":
                    self._draw_key(image, cx, cy)
                elif cell == "D" and not self.doors_open:
                    self._draw_door(image, cx, cy)
        return image

    @staticmethod
    def _draw_key(surface, cx, cy):
        pygame.draw.circle(surface, KEY_COLOR, (cx - 3, cy - 3), 5)
        pygame.draw.rect(surface, KEY_COLOR, (cx - 1, cy - 1, 10, 3))
        pygame.draw.rect(surface, KEY_COLOR, (cx + 5, cy + 1, 3, 5))
        pygame.draw.circle(surface, (60, 40, 0), (cx - 3, cy - 3), 2)

    @staticmethod
    def _draw_door(surface, cx, cy):
        pygame.draw.rect(
            surface,
            DOOR_COLOR,
            (cx - TILE // 2 + 3, cy - 6, TILE - 6, 12),
            border_radius=4,
        )
        for offset in (-6, 0, 6):
            pygame.draw.line(
                surface,
                WHITE,
                (cx + offset, cy - 5),
                (cx + offset, cy + 5),
                width=2,
            )
