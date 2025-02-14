import pygame
from utils.position_generator import generate_random_positions

class GameScreen:
    def __init__(self, game, players):
        self.game = game
        self.players = players
        self.reset_round()
        
    def reset_round(self):
        """Reset player positions and trails for a new round"""
        positions, angles = generate_random_positions(len(self.players))
        
        for player, (pos, angle) in zip(self.players, zip(positions, angles)):
            player.x = pos[0]
            player.y = pos[1]
            player.angle = angle
            player.trail = [(pos[0], pos[1])]  # Reset trail with new starting position
        
    def handle_event(self, event):
        pass
        
    def update(self):
        for player in self.players:
            player.move()
            
    def draw(self):
        self.game.screen.fill((0, 0, 0))
        for player in self.players:
            player.draw(self.game.screen) 