import pygame
import sys
from asteroidfield import *
from constants import *
from player import *
from asteroid import *
from circleshape import *
from shots import *
from logger import log_state, log_event

def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    clock = pygame.time.Clock()
    dt = 0
    Version = pygame.version.ver
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    player = Player(x, y)
    asteroidfield = AsteroidField()
    print("Starting Asteroids with pygame version: ",Version)
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:",SCREEN_HEIGHT)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if CircleShape.collides_with(asteroid,player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if CircleShape.collides_with(asteroid,shot):
                    log_event("asteroid_shot")
                    print("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for draws in drawable:
            draws.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        print(dt)

if __name__ == "__main__":
    main()
