import pygame
import math
from constants import PLAYER_RADIUS, PLAYER_SPEED, TRAIL_WIDTH, PLAYER_COLORS

class Player:
    def __init__(self, name, x, y, left_key, right_key):
        self.name = name
        self.x = x
        self.y = y
        self.trail_color = PLAYER_COLORS[name]  # Get color based on player name
        self.head_color = PLAYER_COLORS["head"]  # Common head color
        self.radius = PLAYER_RADIUS
        self.speed = PLAYER_SPEED
        self.angle = 0  # angle in degrees
        self.left_key = left_key
        self.right_key = right_key
        self.trail = [(x, y)]  # Start trail with initial position
        
    def move(self):
        # Check for key presses and update angle
        keys = pygame.key.get_pressed()
        if keys[self.left_key]:
            self.angle += 5  # Rotate left
        if keys[self.right_key]:
            self.angle -= 5  # Rotate right
            
        # Move forward in current direction
        radian_angle = math.radians(self.angle)
        self.x += self.speed * math.cos(radian_angle)
        self.y -= self.speed * math.sin(radian_angle)  # Subtract because pygame y increases downward
        
        # Add current position to trail
        self.trail.append((self.x, self.y))
        
    def draw(self, screen):
        # Draw the head (circle) with common head color
        pygame.draw.circle(screen, self.head_color, (int(self.x), int(self.y)), self.radius)
        # Draw trail with player's individual color
        if len(self.trail) > 1:
            pygame.draw.lines(screen, self.trail_color, False, self.trail, TRAIL_WIDTH) 