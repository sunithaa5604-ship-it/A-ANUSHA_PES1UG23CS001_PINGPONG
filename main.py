import pygame
import pygame.mixer
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()
# Initialize mixer for sound effects
pygame.mixer.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game loop
# The 'GameEngine' class needs the WIDTH and HEIGHT to initialize components
engine = GameEngine(WIDTH, HEIGHT) 

def main():
    running = True
    
    while running:
        # Check for Pygame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Check for menu input only if the game is over
            if not engine.game_active and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_3:
                    # Best of 3 (Win at 3 points)
                    engine.reset_game(3)
                elif event.key == pygame.K_5:
                    # Best of 5 (Win at 5 points)
                    engine.reset_game(5)
                elif event.key == pygame.K_7:
                    # Best of 7 (Win at 7 points)
                    engine.reset_game(7)
                elif event.key == pygame.K_ESCAPE:
                    # Exit game
                    running = False 
                
        # 1. Update Game State
        if engine.game_active:
            # Game is running: handle input and update physics
            engine.handle_input()
            engine.update()

        # 2. Render (Always render to show the game or the game over menu)
        SCREEN.fill(BLACK)
        engine.render(SCREEN)

        # 3. Update Display
        pygame.display.flip()
        clock.tick(FPS)

    # Clean up Pygame resources after the loop finishes
    pygame.quit()

if __name__ == "__main__":
    main()
