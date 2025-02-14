import pygame
import sys
import os
from screens.controls_screen import ControlsScreen
from screens.game_screen import GameScreen
from screens.loading_screen import LoadingScreen
from datetime import datetime

class Game:
    def __init__(self):
        pygame.init()
        self.width = 800
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Achtung die Kurve")
        self.clock = pygame.time.Clock()
        
        # Add paths for assets
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.asset_path = os.path.join(self.base_path, "assets")
        self.save_path = os.path.join(self.base_path, "saves")
        
        # Initialize with loading screen
        self.current_screen = LoadingScreen(self)

    def run(self):
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    self.current_screen.handle_event(event)
                
                self.current_screen.update()
                self.current_screen.draw()
                pygame.display.flip()
                self.clock.tick(60)
        except Exception as e:
            # Log the error
            with open("error_log.txt", "a") as f:
                f.write(f"{datetime.now()}: {str(e)}\n")
            # Show error message to user
            pygame.quit()
            sys.exit(1)

    def change_screen(self, new_screen):
        self.current_screen = new_screen

if __name__ == "__main__":
    game = Game()
    game.run() 