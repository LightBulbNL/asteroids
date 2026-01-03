import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # creating groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # assigning classes to groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)

    # booting pygame & creating screen
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # initialising clock
    clock = pygame.time.Clock()
    dt = 0

   # creating game objects
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    # starting game loop
    running = True
    while running:
        log_state()

        # enables quit button
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # fill screen with background colour
        screen.fill("black")

        # update all objects in the game
        updatable.update(dt)

        # check for ateroid / player collisions
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # check for asteroid / shot collisions
        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()

        # draw the current game state
        for i in drawable:
            i.draw(screen)

        # show next frame on screen
        pygame.display.flip()

        # update the tick clock
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
