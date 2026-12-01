"""Izgara tabanlı hareket ve oyuncu çizimi."""

import math

import pygame
from pygame.math import Vector2

from constants import BACKGROUND, TILE, YELLOW


class GridEntity:
    """Kare merkezlerinde yön değiştiren varlık."""

    def __init__(self, col, row, speed, color):
        self.x = col * TILE + TILE / 2
        self.y = row * TILE + TILE / 2
        self.speed = speed
        self.color = color
        self.direction = Vector2(0, 0)
        self.desired = Vector2(0, 0)

    @property
    def tile(self):
        return int(self.x // TILE), int(self.y // TILE)

    def set_desired(self, vector):
        self.desired = Vector2(vector)

    def update(self, dt, board):
        col, row = self.tile
        cx = col * TILE + TILE / 2
        cy = row * TILE + TILE / 2
        step = self.speed * dt
        distance = math.hypot(self.x - cx, self.y - cy)

        # Hizalama yalnızca dönüş isteği varsa yapılır; düz ilerlemede konum korunur.
        if distance <= step + 1.0 and self.desired.length_squared():
            desired_walkable = board.is_walkable(
                col + int(self.desired.x), row + int(self.desired.y)
            )
            if self.desired != self.direction and desired_walkable:
                self.x, self.y = cx, cy
                self.direction = Vector2(self.desired)
            elif not self.direction.length_squared() and desired_walkable:
                self.direction = Vector2(self.desired)

        if not self.direction.length_squared():
            return

        if not board.is_walkable(
            col + int(self.direction.x), row + int(self.direction.y)
        ):
            self.x, self.y = cx, cy
            self.direction = Vector2(0, 0)
            return

        next_x = self.x + self.direction.x * step
        next_y = self.y + self.direction.y * step
        next_col, next_row = int(next_x // TILE), int(next_y // TILE)
        if not board.is_walkable(next_col, next_row):
            self.x, self.y = cx, cy
            self.direction = Vector2(0, 0)
        else:
            self.x, self.y = next_x, next_y


class Pacman(GridEntity):
    """Animasyonlu ağız açan oyuncu."""

    def __init__(self, col, row, speed, color=YELLOW):
        super().__init__(col, row, speed, color)
        self.mouth_phase = 0.0

    def update(self, dt, board):
        super().update(dt, board)
        self.mouth_phase = (self.mouth_phase + dt * 11.0) % (math.pi * 2)

    def draw(self, surface):
        cx, cy = int(self.x), int(self.y)
        radius = TILE // 2 - 2
        if self.direction.length_squared():
            opening = 0.12 + 0.34 * abs(math.sin(self.mouth_phase))
            facing = math.atan2(self.direction.y, self.direction.x)
        else:
            opening, facing = 0.22, 0.0

        pygame.draw.circle(surface, self.color, (cx, cy), radius)
        points = [(cx, cy)]
        for index in range(9):
            angle = facing - opening + (2 * opening * index / 8)
            points.append(
                (
                    cx + radius * math.cos(angle),
                    cy + radius * math.sin(angle),
                )
            )
        pygame.draw.polygon(surface, BACKGROUND, points)
        pygame.draw.circle(surface, (255, 255, 230), (cx, cy), 2)
