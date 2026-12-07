"""
Main file. Loads Arcade window and Game View (and eventually others) on top of it. 
"""
import arcade
import consts
from title_screen import TitleScreen

class SnakeGame(arcade.Window):
    """
    Main application class.
    """
    def __init__(self):
        # Call the parent class to set up the window
        super().__init__(consts.WINDOW_WIDTH, consts.WINDOW_HEIGHT, consts.WINDOW_TITLE)

def main():
    """Main function"""
    window = arcade.Window(consts.WINDOW_WIDTH, consts.WINDOW_HEIGHT,
                           consts.WINDOW_TITLE, center_window=True)

    screen_width, screen_height = arcade.get_display_size()

    window.set_location(screen_width - consts.WINDOW_WIDTH,
                        (screen_height - consts.WINDOW_HEIGHT) // 2)
    window.show_view(TitleScreen())
    arcade.run()

if __name__ == "__main__":
    main()
