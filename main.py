import sys
import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_event, log_state
from player import Player

from circleshape import CircleShape
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0 

    updatable = pygame.sprite.Group()
    # groups all objects that need to be drawn
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    # class attr that acts like a static prop - `containers` - is on root `CircleShape`. 
    # Player inherits from `CircleShape`
    # Here, add all Player instances to the updatable and drawable groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable) 

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT/2)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # player.update(dt)
        updatable.update(dt)

        a: pygame.sprite.Sprite
        s: pygame.sprite.Sprite
        for a in asteroids:
            if player.collides_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit(0)

            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()

        screen.fill("black")
        for d in drawable:
            d.draw(screen)
        # player.draw(screen)
        pygame.display.flip()
        # tick returns amt of time elapsed since last call: the delta time
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
