import sys
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from logger import log_state, log_event
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    # empty groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable) #type: ignore
    Asteroid.containers = (asteroids, updatable, drawable) # type: ignore
    Player.containers = (updatable, drawable) # type: ignore

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            # clicking the cross button on the window
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for item in updatable: 
            item.update(dt)
        for item in drawable: 
            item.draw(screen)

        for item in asteroids: 
            if item.collides_with(player):
                log_event("player_hit")
                print("Game Over")
                sys.exit()

        for asteroid in asteroids: 
            for shot in shots: 
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # will pause the game loop until 1/60th of a second passes
        # also returns how much time has elapsed since the last time it was called (delta time) in milliseconds
        dt = clock.tick(60) / 1000  # (convert miliseconds to seconds)
        # refresh the screen (called last)
        pygame.display.flip()


if __name__ == "__main__":
    main()
