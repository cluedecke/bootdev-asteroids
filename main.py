import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids - Press ESC to quit")
    
    print("Window created! Look for the Asteroids window...")
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
        
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    asteroid_field = AsteroidField()

    running = True
    clock = pygame.time.Clock()
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        dt = clock.tick(60) / 1000.0
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collision_detect(player):
                print("Game over!")
                sys.exit()
        
               
        drawable.clear(screen, pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)))
        drawable.update(dt)
        for shot in list(shots):
            for asteroid in list(asteroids):
                if shot.collision_detect(asteroid):
                    asteroid.split()
                    shot.kill()
        
        screen.fill((0, 0, 0)) 
        
        for obj in drawable:
            obj.draw(screen)
        player.draw(screen)  # If player isn't in drawable
            

         
        pygame.display.flip()
   
    print("Game loop ended, closing...")
    pygame.quit()

if __name__ == "__main__":
    main()