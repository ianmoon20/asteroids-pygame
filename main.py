import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0.0
    clock = pygame.time.Clock()
    TICK_RATE = 60

    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    # Adding groups for updating and drawing,
    # These will be attached to by all relevant object classes
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (updatable, drawable, shots)
    AsteroidField.containers = updatable
    asteroidField = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for object in asteroids:
            if player.collides_with(object):
                log_event("player_hit")
                sys.exit()

            for shot in shots:
                if shot.collides_with(object):
                    log_event("asteroid_shot")

                    shot.kill()
                    object.split()

        updatable.update(dt)

        screen.fill("black")

        for object in drawable:
            object.draw(screen)

        pygame.display.flip()

        # tick delays the game to make it run at the desired frame-rate. Also it returns the time since it's last call
        # This means if we divide it by 1000 we can get the number of seconds that have passed since the last frame was generated.
        dt = clock.tick(TICK_RATE) / 1000


if __name__ == "__main__":
    main()
