"""
This file has the basic ideas of the collision detection and round setup
NOTE: eventually this file will be moving the snakes instead of game_view
the stuff I have added is built with that in mind but could also be altered
"""
import arcade
import random
import consts
import collections


CELL_SIZE = consts.CELL_SIZE
GRID_COLS = consts.GRID_COLS
GRID_ROWS = consts.GRID_ROWS


# Movement intervals (seconds per cell)
NORMAL_INTERVAL = consts.NORMAL_INTERVAL
BOOST_INTERVAL = consts.BOOST_INTERVAL

# Fetch starting live and round counts
STARTING_LIVES = consts.STARTING_LIVES
STARTING_ROUNDS = consts.STARTING_ROUNDS
class Round:
    """Manages gameplay for the current round."""
    def __init__(self, snake1, snake2, wall_sprites, objective=None, game_mode = "vs_ai"):

        self.snakes = {
            1: snake1,
            2: snake2
        }

        self.snake_visuals = {
            1: SnakeSprites(snake1),
            2: SnakeSprites(snake2)
        }

        self.spawn_positions = {
            player: snake.segments.copy()
            for player, snake in self.snakes.items()
        }

        self.spawn_directions = {
            player: snake.direction
            for player, snake in self.snakes.items()
        }


        #both accessible as self.snakes[1 or 2] and self.snake_visuals[1 or 2]
        self.wall_sprites = wall_sprites
        self.objective = objective
        self.move_timers = {
            1: 0.0,
            2: 0.0
        }
        self.normal_interval = NORMAL_INTERVAL
        self.boost_interval = BOOST_INTERVAL
       
        # keep track of lives, rounds
        self.lives = {
            1: STARTING_LIVES,
            2: STARTING_LIVES
        }

        self.points = {
            1: 0,
            2: 0
        }

        self.rounds = {
            1: STARTING_ROUNDS,
            2: STARTING_ROUNDS
        }

        self.game_over = False
        # keep track of time till respawn
        self.respawn_timers = {
            1: 0.0,
            2: 0.0
        }

        # whether a snake is respawning currently
        self.respawning = {
            1: False,
            2: False
        }
        self.respawn_delay = 1.5

        

        self.game_mode = game_mode
        self.setup_spawns()

    def update(self, delta_time):
        """Updates and checks for wall and snake collisions. It also checks if snake is boosting"""
        for player, snake in self.snakes.items():
            if self.respawning[player]:
                if self.lives[player] > 0:
                    self.respawn_timers[player] -= delta_time

                    if self.respawn_timers[player] <= 0:
                        opponent = 2 if player == 1 else 1
                        occupied_cells = set(self.snakes[opponent].segments)

                        position, direction = self.choose_spawn(snake, occupied_cells)

                        x, y = position
                        dx, dy = direction

                        snake.segments = [
                            (x - dx * i, y - dy * i)
                            for i in range(len(snake.segments))
                            ]

                        snake.direction = direction
                        snake.next_direction = direction

                        self.snake_visuals[player].sync_positions()

                        self.move_timers[player] = 0.0
                        self.respawning[player] = False

                        print(f"Player {player} respawned!")

                continue

            snake.update_boost(delta_time)

            if snake.is_boosting:
                interval = self.boost_interval
            else:
                interval = self.normal_interval

            self.move_timers[player] += delta_time


            if self.move_timers[player] >= interval:
                # Makes it so it only runs AI if it is in AI game_mode
                if player == 2 and self.game_mode == "vs_ai":
                    self.update_enemy_direction()
                snake.move()
                self.snake_visuals[player].sync_positions()

                # check for wall collisions
                if self.check_wall_collision(self.snake_visuals[player].sprites):
                    self.handle_collision(player)
                    continue

                # check for snake collisions
                if self.check_snake_collision(player):
                    print(f"Player {player} hit the opponent")
                    self.handle_collision(player)

                self.move_timers[player] = 0.0

    def check_wall_collision(self, player):
        """Check if there are collisions between a players head and walls"""
        head = player[0]

        collisions = arcade.check_for_collision_with_list(
            head,
            self.wall_sprites
        )

        return bool(collisions)

    def check_snake_collision(self, player):
        """Check is there are collisions between players"""
        head = self.snake_visuals[player].head

        opponent = 2 if player == 1 else 1

        if self.respawning[opponent]:
            return False

        opponent_sprites = self.snake_visuals[opponent].sprites

        collisions = arcade.check_for_collision_with_list(
            head,
            opponent_sprites
        )

        return bool(collisions)

    def handle_collision(self, player):
        """Handles wall collisions."""
        if self.respawning[player]:
            return

        self.lives[player] -= 1

        print(f"Player {player} lost a life!")
        print(f"Lives remaining: {self.lives[player]}")

        if self.lives[player] <= 0:
            print(f"Player {player} is eliminated!")
            self.respawning[player] = True
            self.rounds[player] -= 1
            if self.rounds == 0:
                self.game_over = True
            return

        self.respawning[player] = True
        self.respawn_timers[player] = self.respawn_delay

    def update_enemy_direction(self):
        """Choose the enemy's direction toward the objective."""

        if self.objective is None:
            return

        enemy = self.snakes[2]

        #runs BFS to find optimal path
        path = self.bfs(enemy.segments[0],self.objective)

        # if there is a path, find the direction that will optimally get it to the goal coords
        if path:
            next_position = path[0]
            new_x = next_position[0] - enemy.segments[0][0]
            new_y = next_position[1] - enemy.segments[0][1]
            direction = (new_x, new_y)

            # if there is a proper direction, sets that as direction
            if enemy.set_direction(direction):
                return

        #checks that neighboring coords are valid
        neighbors = self.get_neighbor_directions(enemy.segments[0])

        # calculates coords and makes direction by looking at coords
        for neighbor in neighbors:
            new_x = neighbor[0] - enemy.segments[0][0]
            new_y = neighbor[1] - enemy.segments[0][1]
            direction = (new_x, new_y)

            if enemy.set_direction(direction):
                break

    def set_objective(self, position):
        """Set the objective's grid position."""
        self.objective = position
    
    def game_over(self):
        return self.game_over
        

    def is_wall(self, position):
        x , y = grid_to_pixel(position)

        return bool(arcade.get_sprites_at_point((x,y),self.wall_sprites))

    def setup_spawns(self):
        """Choose safe starting positions for both snakes."""

        occupied_cells = set()

        for player, snake in self.snakes.items():
            position, direction = self.choose_spawn(snake, occupied_cells)

            x, y = position
            dx, dy = direction

            snake.segments = [
                (x - dx * i, y - dy * i)
                for i in range(len(snake.segments))
            ]

            snake.direction = direction
            snake.next_direction = direction

            occupied_cells.update(snake.segments)

            self.spawn_positions[player] = snake.segments.copy()
            self.spawn_directions[player] = direction

            self.snake_visuals[player].sync_positions()

    def is_valid_spawn(self, position, direction, length, safe_distance=4):
        """Checking for valid spawn location"""

        x, y = position
        dx, dy = direction

        for i in range(-(length - 1), safe_distance + 1):
            cell = (x + dx * i, y + dy * i)

            if not (0 <= cell[0] < GRID_COLS and 0 <= cell[1] < GRID_ROWS):
                return False

            if self.is_wall(cell):
                return False

        return True

    def find_valid_spawns(self, snake):
        """Find all valid starting positions and directions for a snake."""

        valid_spawns = []
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for x in range(GRID_COLS):
            for y in range(GRID_ROWS):
                position = (x, y)

                for direction in directions:
                    if self.is_valid_spawn(position, direction, len(snake.segments)):
                        valid_spawns.append((position, direction))

        return valid_spawns

    def choose_spawn(self, snake, occupied_cells=None):
        """Choose a valid spawn that doesn't overlap another snake."""

        if occupied_cells is None:
            occupied_cells = set()

        valid_spawns = self.find_valid_spawns(snake)
        print(f"Valid spawn locations found: {len(valid_spawns)}")
        safe_spawns = []

        length = len(snake.segments)

        for position, direction in valid_spawns:
            x, y = position
            dx, dy = direction

            body_cells = {
                (x - dx * i, y - dy * i)
                for i in range(length)
            }

            if not body_cells.intersection(occupied_cells):
                safe_spawns.append((position, direction))

        print(f"Occupied cells: {occupied_cells}")
        print(f"Safe spawns remaining: {len(safe_spawns)}")

        if not safe_spawns:
            raise ValueError("No safe spawn positions available!")

        return random.choice(safe_spawns)\

    def get_neighbor_directions(self, position):
        neighbors = []
        occupied = set()
        for snake in self.snakes.values():
            occupied.update(snake.segments)

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for direction in directions:
            new_x = position[0] + direction[0]
            new_y = position[1] + direction[1]
            if (new_x >= 0 and new_x < GRID_COLS) and (new_y >= 0 and new_y < GRID_ROWS):
                neighboring_direction = (new_x, new_y)

                if not self.is_wall(neighboring_direction) and (neighboring_direction not in occupied):
                    neighbors.append(neighboring_direction)

        return neighbors

    def bfs(self, start, goal):
        queue = collections.deque([start])
        visited = {start}
        finder = {}

        while queue:
            curr = queue.popleft()
            if curr == goal:
                break

            elif curr != goal:
                for neighbor in self.get_neighbor_directions(curr):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        finder[neighbor] = curr
                        queue.append(neighbor)

        if goal not in visited:
            return None
        path = []
        curr = goal

        while curr != start:
            path.append(curr)
            curr = finder[curr]

        path.reverse()
        return path



    def is_wall(self, position):
        x , y = grid_to_pixel(position)

        return bool(arcade.get_sprites_at_point((x,y),self.wall_sprites))

    def setup_spawns(self):
        """Choose safe starting positions for both snakes."""

        occupied_cells = set()

        for player, snake in self.snakes.items():
            position, direction = self.choose_spawn(snake, occupied_cells)

            x, y = position
            dx, dy = direction

            snake.segments = [
                (x - dx * i, y - dy * i)
                for i in range(len(snake.segments))
            ]

            snake.direction = direction
            snake.next_direction = direction

            occupied_cells.update(snake.segments)

            self.spawn_positions[player] = snake.segments.copy()
            self.spawn_directions[player] = direction

            self.snake_visuals[player].sync_positions()

    def is_valid_spawn(self, position, direction, length, safe_distance=4):
        """Checking for valid spawn location"""

        x, y = position
        dx, dy = direction

        for i in range(-(length - 1), safe_distance + 1):
            cell = (x + dx * i, y + dy * i)

            if not (0 <= cell[0] < GRID_COLS and 0 <= cell[1] < GRID_ROWS):
                return False

            if self.is_wall(cell):
                return False

        return True

    def find_valid_spawns(self, snake):
        """Find all valid starting positions and directions for a snake."""

        valid_spawns = []
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for x in range(GRID_COLS):
            for y in range(GRID_ROWS):
                position = (x, y)

                for direction in directions:
                    if self.is_valid_spawn(position, direction, len(snake.segments)):
                        valid_spawns.append((position, direction))

        return valid_spawns

    def choose_spawn(self, snake, occupied_cells=None):
        """Choose a valid spawn that doesn't overlap another snake."""

        if occupied_cells is None:
            occupied_cells = set()

        valid_spawns = self.find_valid_spawns(snake)
        print(f"Valid spawn locations found: {len(valid_spawns)}")
        safe_spawns = []

        length = len(snake.segments)

        for position, direction in valid_spawns:
            x, y = position
            dx, dy = direction

            body_cells = {
                (x - dx * i, y - dy * i)
                for i in range(length)
            }

            if not body_cells.intersection(occupied_cells):
                safe_spawns.append((position, direction))

        print(f"Occupied cells: {occupied_cells}")
        print(f"Safe spawns remaining: {len(safe_spawns)}")

        if not safe_spawns:
            raise ValueError("No safe spawn positions available!")

        return random.choice(safe_spawns)\

    def get_neighbor_directions(self, position):
        neighbors = []
        occupied = set()
        for snake in self.snakes.values():
            occupied.update(snake.segments)

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for direction in directions:
            new_x = position[0] + direction[0]
            new_y = position[1] + direction[1]
            if (new_x >= 0 and new_x < GRID_COLS) and (new_y >= 0 and new_y < GRID_ROWS):
                neighboring_direction = (new_x, new_y)

                if not self.is_wall(neighboring_direction) and (neighboring_direction not in occupied):
                    neighbors.append(neighboring_direction)

        return neighbors

    def bfs(self, start, goal):
        queue = collections.deque([start])
        visited = {start}
        finder = {}

        while queue:
            curr = queue.popleft()
            if curr == goal:
                break

            elif curr != goal:
                for neighbor in self.get_neighbor_directions(curr):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        finder[neighbor] = curr
                        queue.append(neighbor)

        if goal not in visited:
            return None
        path = []
        curr = goal

        while curr != start:
            path.append(curr)
            curr = finder[curr]

        path.reverse()
        return path

    def give_life(self, player):
        self.lives[player] += 1
        









def grid_to_pixel(pos):
    """Helper function to convert a grid position to pixel coordinates"""
    x, y = pos

    return (x * CELL_SIZE + CELL_SIZE / 2, y * CELL_SIZE + CELL_SIZE / 2)

class SnakeSprites:
    """Class to manage the snakes as SpriteLists while keeping movement
    logic seperate in snake.py, observes the snakes state and updates sprites accordingly"""

    #NOTE:eventually when Round moves a snake it will look like:
    # init()
    #   self.snake_visual = SnakeSprites(self.snake)
    # on_update()
    #   snake.move() - moves the acutal snake
    #   snake_visual.sync_positions() - observes the snake and updates sprites
    # on_draw() in game_view
    #   self.snake_visual.sprites.draw()
    # all of that together will move the snake and update the sprites to match collisions
    # can be checked using arcades functions

    def __init__(self, snake):
        self.snake = snake
        self.sprites = arcade.SpriteList()

        for position in self.snake.segments:
            sprite = arcade.SpriteSolidColor(CELL_SIZE, CELL_SIZE, color=snake.color)
            sprite.position = grid_to_pixel(position)
            self.sprites.append(sprite)
        # allows us to identify the head as head_sprite = self.sprites[0]

    def sync_positions(self):
        """Update sprite positions to match snake segments"""
        for sprite, position in zip(self.sprites, self.snake.segments):
            sprite.position = grid_to_pixel(position)
    @property
    def head(self):
        """Return  snakes head sprite, allows access as '{variable_for_snake_sprite}.head'"""
        return self.sprites[0]
