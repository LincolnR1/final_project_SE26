# final_project_SE26

## First Sprint Results so far:

Directions: Run main.py and use arrow keys to see the map and control the snake.

Missed this sprint:
- One round of gameplay, the starter variables are there but we did not end up having time to fully implement.
- Simple AI pathfinding with the sprite class and new movement logic, the code is written but there are bugs still. 
- Collisions and window border management, detection is working but as of now nothing happens when a collision is detected. Collision responses are first on the list for the next sprint.

---

## Second Sprint Results:

- [x] Collisions between player/objects and player/player working – medium/essential
- [x] Basic ‘AI’ player – medium/important
- [ ] One round of gameplay functional – hard/essential
- [x] Title screen – easy/nice-to-have

### Collisions
- working
- detection for hitting a wall, detection for hitting players completly working
- Lincoln and Miles worked on this part

### Basic AI player
- the bones are working
- basic AI is implemented, pathfinding needs some updating
- Tsering and Cooper worked on this part

### Title Screen
- completly works, no issues
- Cooper

### pylint
- [ ] bones here
- Tsering

- Whole team worked together using 4-way "pair" programming to put all the individual developments together into the final product for this sprint.

---

## Sprint 3 results

### checklist
- [x] Implement life-based system 
- [x] Develop AI pathfinding further
- [x] At least 2 more maps 
- [x] Collision handling 
- [x] Win screen 
- [x] Player or AI choice screen 
- [x] Make objectives do something

### the life system, collision handling, player / ai choice screen
### Win screen, objectives, maps
- these systems can be seen while playing, they all work as intended
and can be easily interacted with.
- The life system now exists, with objectives giving you 1 life, and hitting something removing 1 life
- the collision handling functions smoothly now, so by hitting something you will respawn and lose a life
- the player / ai choice screen is shown when you boot the game up
- the win screen (game over) is shown when the game finishes
- the maps randomly swap between rounds.

### AI pathfinding
- this can be seen in the col_and_round file, but basically the ai now has pretty good pathfinding towards objectives.

---

## Basic Controls

### Player vs AI
- player uses the arrow keys to move, with right shift to boost

### Player vs Player
- player 1 uses the arrow keys, and right shift to boost
- player 2 uses wasd, and left shift to bosst.

### Winning the game
- at the beginning of every round each player starts with 3 lives
- every time they collide with an obstacle or enemy snake, they lose one life
- when a player loses all their lives the game transitions to another round. the player with remaining lives gets the number of lives remaining added to their points
- at the end of 3 rounds, the player with the most points wins.
- if both players end with the same amount of points its a draw.
