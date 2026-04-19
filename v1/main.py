import os
import sys

# Add the project root directory to Python path
# This MUST come before other project imports
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Now import everything else
import pygame
from screens.controls_screen import ControlsScreen
from screens.game_screen import GameScreen
from screens.loading_screen import LoadingScreen
from utils.error_logger import ErrorLogger
from datetime import datetime
from utils.screen_coordinates import ScreenCoordinates

class Game:
    def __init__(self):
        pygame.init()
        
        # Get the current display info
        display_info = pygame.display.Info()
        self.width = display_info.current_w
        self.height = display_info.current_h
        
        # Set up fullscreen display
        self.screen = pygame.display.set_mode(
            (self.width, self.height), 
            pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF
        )
        pygame.display.set_caption("Achtung die Kurve")
        self.clock = pygame.time.Clock()
        
        # Add paths for assets and logs
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.asset_path = os.path.join(self.base_path, "assets")
        self.save_path = os.path.join(self.base_path, "saves")
        
        # Create logs directory if it doesn't exist
        self.logs_path = os.path.join(self.base_path, "logs")
        if not os.path.exists(self.logs_path):
            os.makedirs(self.logs_path)
            
        # Initialize error logger with custom rotation settings
        log_file = os.path.join(self.logs_path, "error_log.txt")
        self.error_logger = ErrorLogger(
            log_file,
            max_bytes=5*1024*1024,  # 5MB per file
            backup_count=3          # Keep 3 backup files
        )
        
        # Initialize with loading screen
        self.current_screen = LoadingScreen(self)
        
        # Initialize screen coordinate utility
        self.screen_coords = ScreenCoordinates(self.width, self.height)

    def run(self):
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.quit()
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:  # Allow escape to exit fullscreen
                            self.quit()
                    self.current_screen.handle_event(event)
                
                self.current_screen.update()
                self.current_screen.draw()
                pygame.display.flip()
                self.clock.tick(60)
        except Exception as e:
            self.error_logger.log_error(e)
            self.quit()
            
    def quit(self):
        pygame.quit()
        sys.exit()

    def change_screen(self, new_screen):
        self.current_screen = new_screen

if __name__ == "__main__":
    game = Game()
    game.run() 