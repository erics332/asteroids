import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot


def main():

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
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
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable,updatable)


    p = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    af = AsteroidField()


    # main game loop. very important!!

    while True:
        log_state()
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # 1 update everything that needs to be update
        updatable.update(dt)
        
        # check each asteroid for collision with player
        for a in asteroids:
             if a.collides_with(p):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        
        # check each asteroid for collision with shot
        for a in asteroids:
             for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.kill()
                    s.kill()
                    print("Game over!")
                    sys.exit()

                    # how to use kill() correctly    
                    # what happens if you kill an asteroid with the first shot you check. what happends to the loop?
                    # actually kill removes it from the groups, but it still exists? ( so it doesn't get updated / drawn in subsequent frames?)




        # 2 blank out the screen while we draw

        screen.fill("black")
        

        # 3 Draw everything on the screen (on some layer that is not the surface)

        for thing in drawable:
                thing.draw(screen)
        
        # 4 once everything has been drawn, then display all that on the visible surface

        pygame.display.flip()

        # try to wait 1/60 of a second. Also capture how long it really was ("delta time")
        dt = clock.tick(60) / 1000
        print(dt)

        #dt is the variable that drives / determines how far everything moves over the duration of a frame

if __name__ == "__main__":
    main()
