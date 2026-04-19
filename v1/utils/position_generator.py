import random
import math
from utils.globalconstants import (
    WINDOW_WIDTH, 
    WINDOW_HEIGHT, 
    GAME_AREA_MARGIN, 
    MIN_PLAYER_SPACING
)

def generate_random_positions(num_players):
    """
    Generate random starting positions for players ensuring minimum spacing
    Returns: List of (x, y) tuples
    """
    positions = []
    attempts = 0
    max_attempts = 100  # Prevent infinite loops
    
    while len(positions) < num_players and attempts < max_attempts:
        # Generate random position within game area
        x = random.randint(GAME_AREA_MARGIN, WINDOW_WIDTH - GAME_AREA_MARGIN)
        y = random.randint(GAME_AREA_MARGIN, WINDOW_HEIGHT - GAME_AREA_MARGIN)
        
        # Check distance from all existing positions
        valid_position = True
        for pos in positions:
            distance = math.sqrt((x - pos[0])**2 + (y - pos[1])**2)
            if distance < MIN_PLAYER_SPACING:
                valid_position = False
                break
        
        if valid_position:
            positions.append((x, y))
        
        attempts += 1
    
    # If we couldn't generate enough positions, use backup positions
    while len(positions) < num_players:
        angle = 2 * math.pi * len(positions) / num_players
        radius = min(WINDOW_WIDTH, WINDOW_HEIGHT) / 4
        x = WINDOW_WIDTH/2 + radius * math.cos(angle)
        y = WINDOW_HEIGHT/2 + radius * math.sin(angle)
        positions.append((x, y))
    
    # Also generate random angles (0-360 degrees)
    angles = [random.randint(0, 359) for _ in range(num_players)]
    
    return positions, angles 