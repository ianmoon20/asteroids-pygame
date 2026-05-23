from sqlite3.dbapi2 import TimeFromTicks

import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0.0
    clock = pygame.time.Clock()
    TICK_RATE = 60

    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        player.update(dt)

        screen.fill("black")
        player.draw(screen)
        pygame.display.flip()

        # tick delays the game to make it run at the desired frame-rate. Also it returns the time since it's last call
        # This means if we divide it by 1000 we can get the number of seconds that have passed since the last frame was generated.
        dt = clock.tick(TICK_RATE) / 1000


if __name__ == "__main__":
    main()
