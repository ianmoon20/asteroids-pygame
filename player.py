import pygame
from pygame.math import clamp

from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_ACCELERATION,
    PLAYER_DECELERATION,
    PLAYER_MAX_SPEED,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.speed = 0.0
        self.shot_cooldown = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def shoot(self):
        shot = Shot(self.position.x, self.position.y)

        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOOT_SPEED

    def draw(self, screen: pygame.Surface) -> None:
        # Draws a polygon to the screen surface in a certain color with a collection of interconnected points
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def move(self, dt) -> None:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.velocity = forward * self.speed
        self.position += self.velocity * dt

        if abs(self.speed) < 5.0:
            self.speed = 0.0
        elif self.speed > 0.0:
            self.speed = clamp(
                self.speed - PLAYER_DECELERATION * dt,
                -PLAYER_MAX_SPEED,
                PLAYER_MAX_SPEED,
            )
        elif self.speed < 0.0:
            self.speed = clamp(
                self.speed + PLAYER_DECELERATION * dt,
                -PLAYER_MAX_SPEED,
                PLAYER_MAX_SPEED,
            )

    def update(self, dt) -> None:
        self.shot_cooldown += dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotation -= PLAYER_TURN_SPEED * dt
        if keys[pygame.K_d]:
            self.rotation += PLAYER_TURN_SPEED * dt
        if keys[pygame.K_w]:
            self.speed = clamp(
                self.speed + (PLAYER_ACCELERATION * dt),
                -PLAYER_MAX_SPEED,
                PLAYER_MAX_SPEED,
            )
        if keys[pygame.K_s]:
            self.speed = clamp(
                self.speed - (PLAYER_ACCELERATION * dt),
                -PLAYER_MAX_SPEED,
                PLAYER_MAX_SPEED,
            )

        if keys[pygame.K_SPACE]:
            if self.shot_cooldown > PLAYER_SHOOT_COOLDOWN_SECONDS:
                self.shot_cooldown = 0.0
                self.shoot()

        self.move(dt)
