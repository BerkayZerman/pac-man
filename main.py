"""Neon Kaçış — pygame ana döngüsü."""

import sys

import pygame

from game import Game


def main():
    game = Game()
    running = True
    while running:
        dt = min(game.clock.tick(60) / 1000.0, 0.05)
        running = game.handle_events()
        game.update(dt)
        game.draw()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
