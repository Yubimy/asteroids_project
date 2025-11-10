import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroids import Asteroids
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroids.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)

    asteroid_field = AsteroidField()

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)

        for asteroid_obj in asteroids:
            if asteroid_obj.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for fired_shot in shots:
                if asteroid_obj.collides_with(fired_shot):
                    log_event("asteroid_shot")
                    asteroid_obj.split()
                    fired_shot.kill()
                    break
        

        
        screen.fill("black")
        for screen_obj in drawable:
            screen_obj.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60)/1000

        



if __name__ == "__main__":
    main()
