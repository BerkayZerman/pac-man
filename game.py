"""Oyun durumu, ekranlar, çarpışma ve HUD."""

import math

import pygame

import audio
from board import Board
from constants import (
    COLLISION_RADIUS,
    DOWN,
    HEIGHT,
    HUD_BACKGROUND,
    HUD_HEIGHT,
    GHOST_RELEASE_DELAYS,
    KEYS_REQUIRED,
    KEY_COLOR,
    LIVES_START,
    PLAYER_SPEED,
    LEFT,
    POWER_DURATION_BASE,
    POWER_DURATION_MIN,
    POWER_DURATION_PER_LEVEL,
    RIGHT,
    SCORE_GHOST_BASE,
    SCORE_GHOST_MAX,
    SCORE_KEY,
    SCORE_LEVEL_BONUS,
    SCORE_PELLET,
    SCORE_POWER,
    UP,
    WIDTH,
    YELLOW,
)
from enemies import Ghost
from entities import Pacman

DIRECTION_KEYS = {
    pygame.K_UP: UP,
    pygame.K_w: UP,
    pygame.K_DOWN: DOWN,
    pygame.K_s: DOWN,
    pygame.K_LEFT: LEFT,
    pygame.K_a: LEFT,
    pygame.K_RIGHT: RIGHT,
    pygame.K_d: RIGHT,
}


class Game:
    """Durum makinesi ve tüm oyun akışı."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Neon Kaçış — Pac-Man")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 20)
        self.big_font = pygame.font.SysFont("consolas", 46)
        self.sounds = audio.init()
        self.state = "menu"
        self.score = 0
        self.lives = LIVES_START
        self.level = 1
        self.message = ""
        self.message_timer = 0.0
        self._spawn_entities()

    def _spawn_entities(self):
        self.board = Board(self.level)
        self.keys = 0
        self.power_time = 0.0
        self.combo = 0
        self._place_entities()

    def _place_entities(self):
        col, row = self.board.player_spawn
        self.player = Pacman(col, row, PLAYER_SPEED)
        self.ghosts = [
            Ghost(col, row, index, self.level, delay)
            for index, ((col, row), delay) in enumerate(
                zip(self.board.ghost_spawns, GHOST_RELEASE_DELAYS)
            )
        ]

    def _power_duration(self):
        return max(
            POWER_DURATION_MIN,
            POWER_DURATION_BASE - (self.level - 1) * POWER_DURATION_PER_LEVEL,
        )

    def _notify(self, text, seconds=1.6):
        self.message = text
        self.message_timer = seconds

    def start_new_game(self):
        self.score = 0
        self.lives = LIVES_START
        self.level = 1
        self._spawn_entities()
        self.state = "playing"
        self._notify("Başla!", 1.2)
        self.sounds["start"].play()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_q:
                return False

            if self.state == "menu":
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self.start_new_game()

            elif self.state == "playing":
                if event.key in DIRECTION_KEYS:
                    self.player.set_desired(DIRECTION_KEYS[event.key])
                elif event.key in (pygame.K_p, pygame.K_ESCAPE):
                    self.state = "paused"

            elif self.state == "paused":
                if event.key in (pygame.K_p, pygame.K_ESCAPE, pygame.K_RETURN):
                    self.state = "playing"

            elif self.state == "level_complete":
                if event.key == pygame.K_RETURN:
                    self.level += 1
                    self._spawn_entities()
                    self.state = "playing"
                    self._notify(f"Seviye {self.level}", 1.4)

            elif self.state == "game_over":
                if event.key == pygame.K_RETURN:
                    self.start_new_game()
        return True

    def update(self, dt):
        if self.message_timer > 0:
            self.message_timer = max(0.0, self.message_timer - dt)
        if self.state != "playing":
            return

        self.player.update(dt, self.board)
        self._handle_pickup()

        if self.power_time > 0:
            self.power_time = max(0.0, self.power_time - dt)
            if self.power_time == 0:
                self.combo = 0

        frightened = self.power_time > 0
        red = self.ghosts[0]
        for ghost in self.ghosts:
            ghost.update(dt, self.board, self.player, red, frightened)

        lives_before = self.lives
        self._handle_collisions()
        if (
            self.state == "playing"
            and self.lives == lives_before
            and self.board.remaining_pellets() == 0
        ):
            self.score += SCORE_LEVEL_BONUS * self.level
            self.state = "level_complete"
            self.sounds["level"].play()

    def _handle_pickup(self):
        event = self.board.consume(*self.player.tile)
        if event == "pellet":
            self.score += SCORE_PELLET
            self.sounds["pellet"].play()
        elif event == "power":
            self.score += SCORE_POWER
            self.power_time = self._power_duration()
            self.combo = 0
            self.sounds["power"].play()
            self._notify("Güç modu!", 1.2)
        elif event == "key":
            self.keys += 1
            self.score += SCORE_KEY
            self.sounds["key"].play()
            if self.keys >= KEYS_REQUIRED and not self.board.doors_open:
                self.board.open_doors()
                self.sounds["door"].play()
                self._notify("Kapılar açıldı!", 2.0)

    def _handle_collisions(self):
        for ghost in self.ghosts:
            distance = math.hypot(ghost.x - self.player.x, ghost.y - self.player.y)
            if distance > COLLISION_RADIUS:
                continue

            if ghost.mode == "frightened" and ghost.state != "eaten":
                gain = min(SCORE_GHOST_BASE * (2 ** self.combo), SCORE_GHOST_MAX)
                self.score += gain
                self.combo += 1
                ghost.state = "eaten"
                self.sounds["eat_ghost"].play()
                self._notify(f"+{gain}", 0.8)
                continue

            if ghost.state == "eaten":
                continue

            self.lives -= 1
            self.sounds["death"].play()
            if self.lives <= 0:
                self.state = "game_over"
            else:
                self.power_time = 0.0
                self.combo = 0
                self._place_entities()
                self._notify("Can kaybedildi!", 1.5)
            break

    def draw(self):
        now = pygame.time.get_ticks()
        image = self.board.draw(now)
        for ghost in self.ghosts:
            ghost.draw(image, now)
        self.player.draw(image)

        self.screen.fill((0, 0, 0))
        self.screen.blit(image, (0, HUD_HEIGHT))
        self._draw_hud()
        if self.message_timer > 0 and self.state == "playing":
            label = self.font.render(self.message, True, KEY_COLOR)
            rect = label.get_rect(center=(WIDTH // 2, HUD_HEIGHT + 22))
            self.screen.blit(label, rect)
        self._draw_overlay()
        pygame.display.flip()

    def _draw_hud(self):
        pygame.draw.rect(self.screen, HUD_BACKGROUND, (0, 0, WIDTH, HUD_HEIGHT))
        pygame.draw.line(self.screen, (0, 190, 240), (0, HUD_HEIGHT - 2), (WIDTH, HUD_HEIGHT - 2), 2)

        items = [
            (f"SKOR  {self.score:06d}", 16),
            (f"SEVİYE  {self.level}", 210),
            (f"ANAHTAR  {self.keys}/{KEYS_REQUIRED}", 330),
        ]
        for text, x in items:
            self.screen.blit(self.font.render(text, True, (220, 240, 255)), (x, 12))

        self.screen.blit(self.font.render("CAN", True, (220, 240, 255)), (520, 12))
        for index in range(self.lives):
            pygame.draw.circle(self.screen, YELLOW, (572 + index * 22, 22), 7)

        if self.power_time > 0:
            duration = self._power_duration()
            ratio = self.power_time / duration
            pygame.draw.rect(self.screen, (30, 40, 70), (16, 44, 200, 8), border_radius=4)
            pygame.draw.rect(
                self.screen,
                (90, 160, 255),
                (16, 44, int(200 * ratio), 8),
                border_radius=4,
            )

    def _draw_overlay(self):
        if self.state == "playing":
            return
        dim = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        dim.fill((2, 4, 14, 210))
        self.screen.blit(dim, (0, 0))

        if self.state == "menu":
            lines = [
                "NEON KAÇIŞ",
                "Enter ile başla",
                "Ok tuşları / WASD — yön",
                "3 anahtar — 2 kapı",
            ]
        elif self.state == "paused":
            lines = ["DURAKLATILDI", "P veya Esc ile devam et"]
        elif self.state == "level_complete":
            lines = [
                "SEVİYE TAMAMLANDI",
                f"Toplam skor: {self.score}",
                "Enter ile sonraki seviye",
            ]
        else:
            lines = [
                "OYUN BİTTİ",
                f"Skor: {self.score}",
                "Enter ile yeniden dene",
            ]

        for index, text in enumerate(lines):
            font = self.big_font if index == 0 else self.font
            color = YELLOW if index == 0 else (220, 235, 255)
            label = font.render(text, True, color)
            rect = label.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 60 + index * 48))
            self.screen.blit(label, rect)
