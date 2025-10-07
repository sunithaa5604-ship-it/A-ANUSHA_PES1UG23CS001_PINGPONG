import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height, sounds):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        
        # New: Store sound objects
        self.paddle_sound = sounds['paddle']
        self.wall_sound = sounds['wall']
        self.score_sound = sounds['score']


    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            # Play wall bounce sound when y-velocity changes
            self.wall_sound.play()


    def check_collision(self, player, ai):
        # Store original velocity_x to check if a collision occurred
        original_velocity_x = self.velocity_x

        if self.rect().colliderect(player.rect()) or self.rect().colliderect(ai.rect()):
            self.velocity_x *= -1
            
        # Play paddle hit sound if velocity_x was reversed
        if self.velocity_x != original_velocity_x:
            self.paddle_sound.play()


    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        # Play score sound on reset
        self.score_sound.play()


    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
