"""Dört farklı hedef davranışına sahip hayalet yapay zekâsı."""

import math
import random

import pygame
from pygame.math import Vector2

from constants import (
    DIRECTIONS,
    EATEN_SPEED,
    FRIGHTENED_BLUE,
    FRIGHTENED_SPEED,
    GHOST_BASE_SPEED,
    GHOST_COLORS,
    GHOST_SPEED_PER_LEVEL,
    TILE,
    WHITE,
)
from entities import GridEntity

CORNERS = ((19, 1), (1, 1), (19, 19), (1, 19))
HOUSE_EXIT = (10, 8)
HOUSE_CENTER = (10, 10)


class Ghost(GridEntity):
    """Kare merkezinde yön seçen, durum makineli düşman."""

    def __init__(self, col, row, index, level, release_delay):
        speed = GHOST_BASE_SPEED + (level - 1) * GHOST_SPEED_PER_LEVEL
        super().__init__(col, row, speed, GHOST_COLORS[index])
        self.index = index
        self.chase_speed = speed
        self.release_delay = release_delay
        self.base_y = self.y
        self.house_timer = 0.0
        self.state = "house"
        self.mode = "chase"

    def update(self, dt, board, player, red_ghost, frightened):
        if self.state == "house":
            self.house_timer += dt
            self.y = self.base_y + math.sin(self.house_timer * 3.5) * 4
            self.mode = "frightened" if frightened else "chase"
            self.speed = FRIGHTENED_SPEED if frightened else self.chase_speed
            if self.house_timer >= self.release_delay:
                self.state = "leaving"
                self.mode = "frightened" if frightened else "leaving"
                away_from_wall = Vector2(0, -1) if self.tile[0] == 10 else Vector2(-1, 0)
                self.direction = Vector2(away_from_wall)
                self.desired = Vector2(away_from_wall)
            return

        if self.state == "eaten":
            self.mode = "eaten"
            self.speed = EATEN_SPEED
            target = HOUSE_CENTER
        elif self.state == "leaving":
            self.mode = "frightened" if frightened else "leaving"
            self.speed = FRIGHTENED_SPEED if frightened else self.chase_speed
            target = HOUSE_EXIT
        elif frightened:
            self.mode = "frightened"
            self.speed = FRIGHTENED_SPEED
            target = None
        else:
            self.mode = "chase"
            self.speed = self.chase_speed
            target = self._chase_target(player, red_ghost)

        self.desired = self._choose(board, target)
        super().update(dt, board)

        if self.state == "leaving" and self.tile == HOUSE_EXIT:
            self.state = "chase"
            self.mode = "frightened" if frightened else "chase"
        elif self.state == "eaten" and self.tile == HOUSE_CENTER:
            self.state = "leaving"
            self.mode = "frightened" if frightened else "leaving"

    def _chase_target(self, player, red_ghost):
        player_col, player_row = player.tile
        if self.index == 0:
            return player_col, player_row
        if self.index == 1:
            step_x = int(player.direction.x) * 4
            step_y = int(player.direction.y) * 4
            return player_col + step_x, player_row + step_y
        if self.index == 2:
            red_col, red_row = red_ghost.tile if red_ghost else (player_col, player_row)
            return 2 * player_col - red_col, 2 * player_row - red_row
        distance = math.hypot(player_col - self.tile[0], player_row - self.tile[1])
        return (player_col, player_row) if distance > 8 else CORNERS[3]

    def _choose(self, board, target):
        col, row = self.tile
        options = [
            Vector2(direction)
            for direction in DIRECTIONS
            if board.is_walkable(col + int(direction.x), row + int(direction.y))
        ]
        if not options:
            return Vector2(self.direction)

        if self.direction.length_squared():
            reverse = Vector2(-self.direction.x, -self.direction.y)
            if len(options) > 1:
                options = [option for option in options if option != reverse]

        if self.mode == "frightened" or target is None:
            return random.choice(options)

        return min(
            options,
            key=lambda option: (col + int(option.x) - target[0]) ** 2
            + (row + int(option.y) - target[1]) ** 2,
        )

    def draw(self, surface, now):
        cx, cy = int(self.x), int(self.y)
        radius = TILE // 2 - 2

        if self.state == "eaten":
            self._draw_eyes(surface, cx, cy)
            return

        if self.mode == "frightened":
            body = FRIGHTENED_BLUE if int(now / 180) % 2 == 0 else WHITE
        else:
            body = self.color

        pygame.draw.circle(surface, body, (cx, cy - 2), radius)
        pygame.draw.rect(surface, body, (cx - radius, cy - 2, radius * 2, radius + 2))
        width = (radius * 2) / 3
        for index in range(3):
            left = cx - radius + index * width
            pygame.draw.polygon(
                surface,
                body,
                [
                    (left, cy + radius - 5),
                    (left + width / 2, cy + radius),
                    (left + width, cy + radius - 5),
                ],
            )

        if self.mode == "frightened":
            pygame.draw.circle(surface, WHITE, (cx - 5, cy - 4), 2)
            pygame.draw.circle(surface, WHITE, (cx + 5, cy - 4), 2)
            pygame.draw.line(surface, WHITE, (cx - 6, cy + 4), (cx - 2, cy + 1), 2)
            pygame.draw.line(surface, WHITE, (cx - 2, cy + 1), (cx + 2, cy + 4), 2)
            pygame.draw.line(surface, WHITE, (cx + 2, cy + 4), (cx + 6, cy + 1), 2)
        else:
            self._draw_eyes(surface, cx, cy)

    def _draw_eyes(self, surface, cx, cy):
        look_x = int(self.direction.x) * 2
        look_y = int(self.direction.y) * 2
        for eye_x in (cx - 5, cx + 5):
            pygame.draw.circle(surface, WHITE, (eye_x, cy - 3), 5)
            pygame.draw.circle(
                surface,
                (20, 30, 95),
                (eye_x + look_x, cy - 3 + look_y),
                2,
            )
