import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import *
from asteroid import *
from asteroidfield import AsteroidField

def main():
    pygame.init()

    updatable = pygame.sprite.Group() # Objetos que se pueden actualizar
    drawable = pygame.sprite.Group() # Objetos que se pueden dibujar
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable) # Cualquier instance de la clase Player, sera agregada a ambos grupos.
    Asteroid.containers =  (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    clock = pygame.time.Clock()
    asteroid_field = AsteroidField()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)


    #print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        log_state()

        for event in pygame.event.get(): # Actualizar el juego
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt) # Input de jugador
        for asteroid_object in asteroids:
            if player.collides_with(asteroid_object) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shots_object in shots:
                if shots_object.collides_with(asteroid_object) == True:
                    log_event("asteroid_shot")
                    shots_object.kill()
                    asteroid_object.split()


        screen.fill("black") # Dibuja en nuestar variable "screen"
        for drawing in drawable: # Grupo de drawables
            drawing.draw(screen) # Dibuja cada drawable en el grupo

        pygame.display.flip()

        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
