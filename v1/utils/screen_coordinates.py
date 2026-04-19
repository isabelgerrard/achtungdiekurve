class ScreenCoordinates:
    """Utility class for handling screen coordinate transformations"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_center = (screen_width // 2, screen_height // 2)
    
    def to_screen_pos(self, relative_pos):
        """Convert a position relative to center (0,0) into screen coordinates"""
        return (
            self.screen_center[0] + relative_pos[0],
            self.screen_center[1] + relative_pos[1]
        )
    
    def to_screen_rect(self, relative_rect):
        """Convert a rectangle's coordinates relative to center into screen coordinates"""
        return (
            self.screen_center[0] + relative_rect[0],  # left
            self.screen_center[1] + relative_rect[1],  # top
            self.screen_center[0] + relative_rect[2],  # right
            self.screen_center[1] + relative_rect[3]   # bottom
        )
    
    def from_screen_pos(self, screen_pos):
        """Convert screen coordinates to center-relative coordinates"""
        return (
            screen_pos[0] - self.screen_center[0],
            screen_pos[1] - self.screen_center[1]
        ) 