"""The view of the main game window"""
import random
import arcade
import key_controller
import snake
from col_and_round import Round
import consts
import title_screen


#Note to self, for camera, for the game to fit like we want it to:
# Window configuration
WIDTH = consts.WIDTH
HEIGHT = consts.HEIGHT
CELL_SIZE = consts.CELL_SIZE

# For spawning in objectives
GRID_COLS = WIDTH // CELL_SIZE
GRID_ROWS = HEIGHT // CELL_SIZE

# for time checking
CHECK_TIME = consts.CHECK_TIME

#maps init
MAPS_01 = consts.MAP_01
MAPS_02 = consts.MAP_02
MAPS_03 = consts.MAP_03
MAPS_LIST = [MAPS_01, MAPS_02, MAPS_03]

#game over
game_over = False

class GameView(arcade.View):
    """The view of the main game window, loads in the objectives and movement"""
    def __init__(self, game_mode, rounds, results):
        super().__init__()
        # if rounds <= 0:
        #     return
        self.rounds = rounds
        self.game_mode = game_mode
        self.results = results
        self.key_controller = key_controller.KeyController()
        # self.tile_map


        self.setup()
    
    def setup(self):
        self.background_color = arcade.csscolor.LIGHT_GREEN
        self.tile_map = None
        
        #creates snakes, no clue if the coords are what we want them to be or not yet though
        self.player_snake = snake.Snake(start_position=(5, 4), direction=(1, 0),
                                        length=3, color=arcade.csscolor.GREEN)
        self.enemy_snake = snake.Snake(start_position=(15, 4), direction=(-1, 0),
                                       color=arcade.csscolor.RED)
        # self.barrier_list = arcade.AStarBarrierList(self.enemy_snake,
        self.round = None
        self.scene = None
        self.go_check = 0
        #arcade.enable_timings()
        self.MAP_LIST = [MAPS_01, MAPS_02, MAPS_03]
        self.current_map = self.MAP_LIST.pop()

    def next_round(self):
        #get last map from MAP_LISt
        self.current_map = self.MAP_LIST.pop()
        
        self.background_color = arcade.csscolor.LIGHT_GREEN
        self.tile_map = None
        self.round = None
        self.rounds -= 1
        self.scene = None
        self.go_check = 0
        #arcade.enable_timings()
        
        #self.player_snake.clear()
        #self.enemy_snake.clear()

        
        self.player_snake = snake.Snake(start_position=(5, 4), direction=(1, 0),
                                        length=3, color=arcade.csscolor.GREEN)
        self.enemy_snake = snake.Snake(start_position=(15, 4), direction=(-1, 0),
                                       color=arcade.csscolor.RED)
        if self.rounds > 0:
            print("STARTING NEW ROUND")
            self.window.show_view(GameView(self.game_mode, self.rounds, self.results))
        else:
            self.window.show_view(title_screen.GameOverView(self.results))


    def occupied_cells(self) -> set:
        """Basically goes through cells and keeps track of ones where the snake is,"""
        cells = set()
        for current_snake in (self.player_snake, self.enemy_snake):
            cells.update(current_snake.segments)
        return cells

    def spawn_objective(self) -> None:
        """Spawns the square in a random spot for which is not being occupied."""
        occupied = self.occupied_cells()
        free_cells = [(col, row)
                      for col in range(GRID_COLS)
                      for row in range(GRID_ROWS)
                      if (col, row) not in occupied
                      if not self.round.is_wall((col,row))]
        self.round.set_objective(random.choice(free_cells))

    def draw_objective(self) -> None:
        """Draws the objective square(the goal)"""
        if self.round.objective is None:
            return
        col, row = self.round.objective
        arcade.draw_lbwh_rectangle_filled(
            col * CELL_SIZE + 2, row * CELL_SIZE + 2,
            CELL_SIZE - 4, CELL_SIZE - 4,
            arcade.color.ELECTRIC_BLUE,
            )

    def check_objective(self) -> None:
        """Checks if the snake head has hit the objective."""
        for current_snake in (self.player_snake, self.enemy_snake):
            if current_snake.segments[0] == self.round.objective:
                if current_snake == self.player_snake:
                    self.round.give_life(1)
                else:
                    self.round.give_life(2)
                self.spawn_objective()
                return

    def on_key_press(self, symbol, modifiers):
        """Controls keyboard input."""
        movement = self.key_controller.get_movement(symbol)
        if movement is not None:
            player, direction = movement

            # makes it so if game_mode is 2 player allows for handle of movements for player 2
            if player == 1 or (player ==2 and self.game_mode =="2_player"):
            # Next line is a just and idea as we do not have anything implemented yet
                self.handle_movement(player, direction)

        boost_player = self.key_controller.get_boost(symbol)

        if boost_player == 1:
            self.player_snake.set_boosting(True)

        elif boost_player == 2 and self.game_mode == "2_player":
            self.enemy_snake.set_boosting(True)

    def on_key_release(self, symbol, modifiers):
        """Stops boosting when the key is released."""
        boost_player = self.key_controller.get_boost(symbol)

        if boost_player == 1:
            self.player_snake.set_boosting(False)
        elif boost_player == 2 and self.game_mode == "2_player":
            self.enemy_snake.set_boosting(False)

    def handle_movement(self, player, direction):
        """handles snakes as far as what is what and who is who"""
        if player == 1:
            selected_snake = self.player_snake
        elif player == 2:
            selected_snake = self.enemy_snake
        else:
            return None
        # sets snake direction
        return selected_snake.set_direction(direction)

    def on_show_view(self):
        """Loads in all the snake games maps here"""
        layer_options = {
            "Walls": {"use_spatial_hash": True,
                      "scaling": 1.0},
            "Background": {"use_spatial_hash": False,
                           "scaling": 1.0},
            }
        self.current_map  = random.choice(MAPS_LIST)
        self.tile_map = arcade.load_tilemap(self.current_map,
                                            scaling=1, layer_options=layer_options)
        self.scene = arcade.Scene.from_tilemap(self.tile_map)
        

        wall_sprites = self.scene.get_sprite_list("Walls")

        self.round = Round(
            self.player_snake,
            self.enemy_snake,
            wall_sprites,
            objective=(12,8),
            game_mode = self.game_mode
        )
        self.spawn_objective()
       # self.physics_engine = arcade.PhysicsEngineSimple(walls=self.scene["Walls"])

    def on_update(self, delta_time):
        """Update boost energy and snake movement."""
        self.round.update(delta_time)
        self.check_objective()
        self.go_check += delta_time
        # if self.go_check >= CHECK_TIME:
        #     print("checked")
        if self.round.round_over:
            if self.rounds <= 0:
                self.game_mode = True
            else:
                self.results[0] += self.round.lives[1]
                self.results[1] += self.round.lives[2]
                self.next_round()
            
            #self.go_check = 0

    def on_draw(self):
        """Render the screen."""
        self.clear()
        
        self.scene.draw()
        self.draw_objective()

        self.round.snake_visuals[1].sprites.draw()
        self.round.snake_visuals[2].sprites.draw()

        arcade.draw_text(
            f"FPS: {arcade.get_fps():.1f}",
            10, 10,
            arcade.color.WHITE,
            14
        )

        arcade.draw_text(
            f"Player 1 Lives: {self.round.lives[1]}",
            20, self.window.height - 40,
            arcade.color.BLACK,
            18
        )

        arcade.draw_text(
            f"Player 2 Lives: {self.round.lives[2]}",
            780, self.window.height - 40,
            arcade.color.BLACK,
            18
        )

        bar_width = 180
        bar_height = 15
        bar_y = self.window.height - 70

        p1_ratio = self.player_snake.boost_energy / self.player_snake.max_boost_energy

        arcade.draw_lbwh_rectangle_filled(
            20, bar_y, bar_width, bar_height,
            arcade.color.DARK_GRAY
        )

        arcade.draw_lbwh_rectangle_filled(
            20, bar_y, bar_width * p1_ratio, bar_height,
            arcade.color.GREEN
        )

        p2_ratio = self.enemy_snake.boost_energy / self.enemy_snake.max_boost_energy

        arcade.draw_lbwh_rectangle_filled(
            770, bar_y, bar_width, bar_height,
            arcade.color.DARK_GRAY
        )

        arcade.draw_lbwh_rectangle_filled(
            770, bar_y, bar_width * p2_ratio, bar_height,
            arcade.color.RED
        )

        arcade.draw_text(
            f"{self.rounds}",
            300, self.window.height - 40,
            arcade.color.BLACK,
            18
        )
