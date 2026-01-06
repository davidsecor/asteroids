import pygame, sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #create a clock object to control game speed
    game_clock = pygame.time.Clock()
    dt = 0

    #create object groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable,updatable)

    #create player
    player_1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    ast_field = AsteroidField()

    #infinite game loop
    while True:
        
        #log the game state in game_state.json1
        log_state()

        #check for exit event (x button in window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #make a black screen
        screen.fill("black")
        
        updatable.update(dt)

        for ast in asteroids:
            if ast.collides_with(player_1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sht in shots:
                if ast.collides_with(sht):
                    log_event("asteroid_shot")
                    ast.split()
                    sht.kill()  

        for thing in drawable:
            thing.draw(screen)

        #refresh game state
        pygame.display.flip()

        #control speed to 60 fps and update delta (dt) variable
        dt = (game_clock.tick(60)/1000)

if __name__ == "__main__":
    main()
