import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.game_active = True
        self.WINNING_SCORE = 5

        # Load sound effects
        sounds = {
            'paddle': pygame.mixer.Sound('paddle_hit.wav'),
            'wall': pygame.mixer.Sound('wall_bounce.wav'),
            'score': pygame.mixer.Sound('score.wav')
        }

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        
        # FIX: Pass the sounds dictionary to Ball to resolve the TypeError
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height, sounds)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def check_game_over(self):
        if self.player_score >= self.WINNING_SCORE:
            self.game_active = False
            self.winner = "Player"
        elif self.ai_score >= self.WINNING_SCORE:
            self.game_active = False
            self.winner = "AI"

    def reset_game(self, winning_score=5):
        self.WINNING_SCORE = winning_score
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_active = True
        self.winner = None

    def update(self):
        if self.game_active:
            self.ball.move()
            # Note: check_collision now handles paddle hits and dynamic angle changes
            self.ball.check_collision(self.player, self.ai)

            if self.ball.x <= 0:
                self.ai_score += 1
                self.ball.reset()
                self.check_game_over()
            elif self.ball.x >= self.width:
                self.player_score += 1
                self.ball.reset()
                self.check_game_over()

            self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        
        if self.game_active:
            pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        
        # Draw center line
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4 - player_text.get_width()//2, 20))
        screen.blit(ai_text, (self.width * 3//4 - ai_text.get_width()//2, 20))
        
        # Game Over Menu
        if not self.game_active:
            winner_text = self.font.render(f"{self.winner} Wins!", True, WHITE)
            menu_text_1 = self.font.render("--- Choose Next Match Length ---", True, WHITE)
            menu_text_3 = self.font.render("[3] Best of 3 (Win at 3)", True, WHITE)
            menu_text_5 = self.font.render("[5] Best of 5 (Win at 5)", True, WHITE)
            menu_text_7 = self.font.render("[7] Best of 7 (Win at 7)", True, WHITE)
            menu_text_exit = self.font.render("[ESC] Exit Game", True, WHITE)
            
            center_x = self.width // 2
            
            # Draw Winner Message
            screen.blit(winner_text, (center_x - winner_text.get_width() // 2, self.height // 2 - 100))
            
            # Draw Menu
            screen.blit(menu_text_1, (center_x - menu_text_1.get_width() // 2, self.height // 2 - 20))
            screen.blit(menu_text_3, (center_x - menu_text_3.get_width() // 2, self.height // 2 + 30))
            screen.blit(menu_text_5, (center_x - menu_text_5.get_width() // 2, self.height // 2 + 70))
            screen.blit(menu_text_7, (center_x - menu_text_7.get_width() // 2, self.height // 2 + 110))
            screen.blit(menu_text_exit, (center_x - menu_text_exit.get_width() // 2, self.height // 2 + 160))
