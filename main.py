import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #create a clock object to control game speed
    game_clock = pygame.time.Clock()
    dt = 0

    #create player
    player_1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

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
        
        player_1.update(dt)

        player_1.draw(screen)

        #refresh game state
        pygame.display.flip()

        #control speed to 60 fps and update delta (dt) variable
        dt = (game_clock.tick(60)/1000)

if __name__ == "__main__":
    main()
