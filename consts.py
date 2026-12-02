"""Constants used in the project."""
# Window configuration
WINDOW_WIDTH = 960
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Cracked Snake Game"
#Snake size
CELL_SIZE = 32
# Movement intervals (seconds per cell)
NORMAL_INTERVAL = 0.15
BOOST_INTERVAL = 0.075
# For spawning in objectives
WIDTH = 800
HEIGHT = 600
GRID_COLS = WIDTH // CELL_SIZE
GRID_ROWS = HEIGHT // CELL_SIZE

#for rounds + game_over checking
CHECK_TIME = 100
STARTING_ROUNDS = 3
STARTING_LIVES = 3

#maps
MAP_01 = "maps/CS3050_final_project_level1.tmx"
MAP_02 = "maps/CS3050_final_project_level2.tmx"
MAP_03 = "maps/CS3050_final_project_level3.tmx"
