#RB - Reid Brabazon
#[LG] - Luca Giurgean
#G - Graham Brake
#A - Amaar Khan
import pygame as pg
import json
from enemy import Enemy
from world import World
from turret import Turret
from button import Button
import constants as c

#initialise pygame
pg.init()

#create clock
# A clock object was created using pg.time.Clock() to control the game's frame rate and timing. [LG]
clock = pg.time.Clock()

#create game window
# The game window was created using pg.display.set_mode(). [LG]
# The window width was calculated by adding SCREEN_WIDTH and SIDE_PANEL from the constants file. [LG]
# SCREEN_HEIGHT determined the height of the game window. [LG]
screen = pg.display.set_mode((c.SCREEN_WIDTH + c.SIDE_PANEL, c.SCREEN_HEIGHT))
# The game window's title was set to "Tower Defence". [LG]
pg.display.set_caption("Tower Defence")

#game variables
# game_over was set to False to indicate that the game had not ended yet. [LG]
game_over = False
# game_outcome was set to 0 to represent that there was no win or loss yet. [LG]
# A value of -1 represented a loss, while a value of 1 represented a win. [LG]
game_outcome = 0# -1 is loss & 1 is win
# level_started was set to False to indicate that the current wave had not started yet. [LG]
level_started = False
# The time when the game began was recorded using pg.time.get_ticks(). [LG]
# This variable was later used to determine when the next enemy could be spawned. [LG]
last_enemy_spawn = pg.time.get_ticks()
# placing_turrets was set to False to indicate that the player was not currently placing a turret. [LG]
placing_turrets = False
# selected_turret was set to None because no turret had been selected yet. [LG]
selected_turret = None

#load images
#map
# The map image was loaded from the levels folder and its transparency information was preserved using convert_alpha(). [LG]
map_image = pg.image.load('levels/level.png').convert_alpha()
#turret spritesheets
# An empty list was created to store the different turret spritesheets. [LG]
turret_spritesheets = []
# A for loop was used to load each turret spritesheet, starting at level 1 and continuing up to TURRET_LEVELS. [LG]
# range(1, c.TURRET_LEVELS + 1) generated the turret levels, including the final level. [LG]
for x in range(1, c.TURRET_LEVELS + 1):
  # The turret image for the current level was loaded using the value of x in the file path. [LG]
  # The f-string inserted the current value of x into the image filename. [LG]
  # convert_alpha() preserved transparency in the loaded image. [LG]
  turret_sheet = pg.image.load(f'assets/images/turrets/turret_{x}.png').convert_alpha()
  # The loaded spritesheet was added to the turret_spritesheets list using append(). [LG]
  turret_spritesheets.append(turret_sheet)
#individual turret image for mouse cursor
# An individual turret image was loaded to be displayed beside the mouse cursor when the player was placing a turret. [LG]
cursor_turret = pg.image.load('assets/images/turrets/cursor_turret.png').convert_alpha()
#enemies
# A dictionary was created to store the images for the four different enemy types. [LG]
# Each dictionary key was connected to the image belonging to that enemy type. [LG]
# The image files were loaded using pg.image.load(), which retrieved the image from the specified file path. [LG]
# convert_alpha() was used to preserve transparency in the enemy images. [LG]
enemy_images = {
  "weak": pg.image.load('assets/images/enemies/enemy_1.png').convert_alpha(),
  "medium": pg.image.load('assets/images/enemies/enemy_2.png').convert_alpha(),
  "strong": pg.image.load('assets/images/enemies/enemy_3.png').convert_alpha(),
  "elite": pg.image.load('assets/images/enemies/enemy_4.png').convert_alpha()
}
#buttons
buy_turret_image = pg.image.load('assets/images/buttons/buy_turret.png').convert_alpha()
cancel_image = pg.image.load('assets/images/buttons/cancel.png').convert_alpha()
upgrade_turret_image = pg.image.load('assets/images/buttons/upgrade_turret.png').convert_alpha()
xp_upgrade_image = pg.image.load('assets/images/buttons/upgrade_turret_xp.png').convert_alpha()
begin_image = pg.image.load('assets/images/buttons/begin.png').convert_alpha()
restart_image = pg.image.load('assets/images/buttons/restart.png').convert_alpha()
fast_forward_image = pg.image.load('assets/images/buttons/fast_forward.png').convert_alpha()
#gui
heart_image = pg.image.load("assets/images/gui/heart.png").convert_alpha()
coin_image = pg.image.load("assets/images/gui/coin.png").convert_alpha()
logo_image = pg.image.load("assets/images/gui/logo.png").convert_alpha()

#load sounds
shot_fx1 = pg.mixer.Sound('assets/audio/shot.wav')
shot_fx1.set_volume(0.5)
shot_fx2 = pg.mixer.Sound('assets/audio/alien-blaster-shot-0.5s.wav')
shot_fx2.set_volume(0.5)
shot_fx3 = pg.mixer.Sound('assets/audio/powerful-laser-shot-0.5s-quieter.wav')
shot_fx3.set_volume(0.5)

#RB: load the levels json data(tilemap+waypoints), which world reads in process_data
with open('levels/level.tmj') as file:
  world_data = json.load(file)

#load fonts for displaying text on the screen
text_font = pg.font.SysFont("Consolas", 24, bold = True)
large_font = pg.font.SysFont("Consolas", 36)

#function for outputting text onto the screen
def draw_text(text, font, text_col, x, y): ## This function can be called to create text in a specified location based on certain events that occur throughout the game - G
  img = font.render(text, True, text_col)
  screen.blit(img, (x, y))

def display_data(): ## This function updates the screen for every repeat of the game loop.
  ## The properties displayed include the panel background, panel border, logo, level text, health, money - G
  #RB: draw panel
  pg.draw.rect(screen, "maroon", (c.SCREEN_WIDTH, 0, c.SIDE_PANEL, c.SCREEN_HEIGHT))
  pg.draw.rect(screen, "grey0", (c.SCREEN_WIDTH, 0, c.SIDE_PANEL, 400), 2)
  screen.blit(logo_image, (c.SCREEN_WIDTH, 400))
  #RB: show the current level, health and money, which are all stored in World
  draw_text("LEVEL: " + str(world.level), text_font, "grey100", c.SCREEN_WIDTH + 10, 10)
  screen.blit(heart_image, (c.SCREEN_WIDTH + 10, 35))
  draw_text(str(world.health), text_font, "grey100", c.SCREEN_WIDTH + 50, 40)
  screen.blit(coin_image, (c.SCREEN_WIDTH + 10, 65))
  draw_text(str(world.money), text_font, "grey100", c.SCREEN_WIDTH + 50, 70)


def create_turret(mouse_pos):
  mouse_tile_x = mouse_pos[0] // c.TILE_SIZE #Finds the X cord of where your mouse is - A
  mouse_tile_y = mouse_pos[1] // c.TILE_SIZE #Finds the Y cord of where your mouse is - A
  #calculate the sequential number of the tile (The tiles counting number if you lined up  every square in one straight row. Done because game stores map as one long list instead of a 2D grid - A
  mouse_tile_num = (mouse_tile_y * c.COLS) + mouse_tile_x
  #check if that tile is grass, 7 is a grass tile - A
  if world.tile_map[mouse_tile_num] == 7:
    #check that there isn't already a turret there
    space_is_free = True
    for turret in turret_group: #Iterates through every turret thats been made - A
      if (mouse_tile_x, mouse_tile_y) == (turret.tile_x, turret.tile_y): #Checks if there is already a turret that has been placed at those coordinates - A
        space_is_free = False
    #if it is a free space then create turret
    if space_is_free == True:
      new_turret = Turret(turret_spritesheets, mouse_tile_x, mouse_tile_y, shot_fx1, shot_fx2, shot_fx3) #Will create turret if no turret already there - A
      turret_group.add(new_turret)
      #deduct cost of turret
      world.money -= c.BUY_COST #Lose money when you buy turret - A

def select_turret(mouse_pos):
  mouse_tile_x = mouse_pos[0] // c.TILE_SIZE #Gets x mouse position - A
  mouse_tile_y = mouse_pos[1] // c.TILE_SIZE #Gets y mouse position - A
  for turret in turret_group: #Iterates through all the turrets made - A
    if (mouse_tile_x, mouse_tile_y) == (turret.tile_x, turret.tile_y): #Check if mouse coordinates align with the turret coordinates - A
      return turret

def clear_selection():
  for turret in turret_group: #Iterate through turrets - A
    turret.selected = False #the turret selected variable will be false, called in event handler - A

#RB: create the World object, which holds the game state (level, health, money, enemies)
world = World(world_data, map_image)
#RB: extract the tile map and enemy path from the level data
world.process_data()
#RB: build the shuffled list of enemies for the current level
world.process_enemies()

#create groups
enemy_group = pg.sprite.Group()
turret_group = pg.sprite.Group()

#create buttons
turret_button = Button(c.SCREEN_WIDTH + 30, 120, buy_turret_image, True) ## This creates the buy turret button with a single click attribute - G
cancel_button = Button(c.SCREEN_WIDTH + 50, 180, cancel_image, True) ## This creates the cancel button with a single click attribute - G
upgrade_button = Button(c.SCREEN_WIDTH + 5, 180, upgrade_turret_image, True) ## This creates the upgrade turret button with a single click attribute - G
xp_upgrade_button = Button(c.SCREEN_WIDTH + 5, 180, xp_upgrade_image, True)
begin_button = Button(c.SCREEN_WIDTH + 60, 295, begin_image, True) ## This creates the begin button with a single click attribute - G
restart_button = Button(310, 300, restart_image, True) ## This creates the restart button with a single click attribute - G
fast_forward_button = Button(c.SCREEN_WIDTH + 50, 345, fast_forward_image, True) ## This creates the fast-forward button with a hold to click attribute - G

#game loop
run = True
while run: ## This will run the game until the loop is broken by game over being changed to true

  clock.tick(c.FPS) ## The clock/game speed is set using the FPS value from constants - G

  #########################
  # UPDATING SECTION
  #########################

  if game_over == False: ## This section checks if the player won or lost the game, changing the value of game_outcome based on win/loss conditions - G
    #RB: player looses once world health is equal to 0
    if world.health <= 0:
      game_over = True
      game_outcome = -1 #loss
    #RB: player wins when the level counter goes past the final level
    if world.level > c.TOTAL_LEVELS:
      game_over = True
      game_outcome = 1 #win

    #update groups
    enemy_group.update(world) ## These update methods allow the enemies and turrets to update their positions for every clock tick. For example, the enemies move closer to the waypoint - G
    turret_group.update(enemy_group, world)

    #highlight selected turret
    if selected_turret: # This allows for upgradability of a certain turret object when it is clicked
      selected_turret.selected = True

  #########################
  # DRAWING SECTION
  #########################

  #RB: draw the map image form world as the background, before anything else
  world.draw(screen)

  #draw groups
  enemy_group.draw(screen) # renders enemies based on their updated properties
  for turret in turret_group:
    turret.draw(screen)

  display_data() ## Calls the function which draws the side panel displaying information about the game - G

  if game_over == False: # Starts the game - G
    #check if the level has been started or not
    if level_started == False:
      if begin_button.draw(screen): ## Starts the level when the begin button is clicked. - G
        level_started = True
    else:
      #RB:reset to normal speed each frame, then double it
      # toggle between fast and normal speed everytime the button is clicked
      if fast_forward_button.draw(screen): ## The world speed is doubled when the fast forward button is held, as its single_click quality is false - G
        if world.game_speed == 1:
          world.game_speed = 2
        else:
          world.game_speed = 1

      #spawn enemies
      if pg.time.get_ticks() - last_enemy_spawn > c.SPAWN_COOLDOWN:
        #RB: only spawn if world still has unspawned enemies in its list
        if world.spawned_enemies < len(world.enemy_list):
          #RB: pick the next enemy type from world's shuffled list
          enemy_type = world.enemy_list[world.spawned_enemies]
          #RB: give the enemy worlds waypoints so it knows the path to follow
          enemy = Enemy(enemy_type, world.waypoints, enemy_images)
          #RB: count the spawned enemy so the next one in the list is used next time
          enemy_group.add(enemy)
          world.spawned_enemies += 1
          last_enemy_spawn = pg.time.get_ticks()

    #check if the wave is finished
    #RB: level is over when every enemy has been killed or has reached the end of the path
    if world.check_level_complete() == True:
      #RB: give the level reward, then move on to the next level
      world.money += c.LEVEL_COMPLETE_REWARD
      world.level += 1
      #RB: clear the old enemy counts and list, then load enemies for the new level
      level_started = False
      last_enemy_spawn = pg.time.get_ticks()
      world.reset_level()
      if world.level <= c.TOTAL_LEVELS:
        world.process_enemies()

    #draw buttons
    #button for placing turrets
    #for the "turret button" show cost of turret and draw the button
    draw_text(str(c.BUY_COST), text_font, "grey100", c.SCREEN_WIDTH + 215, 135)
    screen.blit(coin_image, (c.SCREEN_WIDTH + 260, 130))
    if turret_button.draw(screen):
      placing_turrets = True
    #if placing turrets then show the cancel button as well
    if placing_turrets == True:
      #show cursor turret
      cursor_rect = cursor_turret.get_rect()
      cursor_pos = pg.mouse.get_pos()
      cursor_rect.center = cursor_pos
      if cursor_pos[0] <= c.SCREEN_WIDTH:
        screen.blit(cursor_turret, cursor_rect)
      if cancel_button.draw(screen):
        placing_turrets = False
    #if a turret is selected then show the upgrade button
    if selected_turret:
      #if a turret can be upgraded then show the upgrade button
      if selected_turret.upgrade_level < c.GOLD_UPGRADE_MAX_LEVEL:
        #show cost of upgrade and draw the button
        draw_text(str(c.UPGRADE_COST), text_font, "grey100", c.SCREEN_WIDTH + 215, 195)
        #show current xp for turret
        draw_text("XP: " + str(selected_turret.xp), text_font, "cyan", c.SCREEN_WIDTH + 10, 240)
        screen.blit(coin_image, (c.SCREEN_WIDTH + 260, 190))
        if upgrade_button.draw(screen):
          #RB: only allow the upgrade if the player has enough money in World
          if world.money >= c.UPGRADE_COST:
            selected_turret.upgrade()
            #RB: only place a turret if the player has enough money in World
            world.money -= c.UPGRADE_COST
            #Stop this click from instantly firing the XP button
            xp_upgrade_button.clicked = True
      elif selected_turret.upgrade_level < c.TURRET_LEVELS:
        # xp upgrade (levels 5-6)
        xp_cost = c.XP_UPGRADE_COSTS[selected_turret.upgrade_level + 1]
        draw_text(f' {str(selected_turret.xp)} / {str(xp_cost)} XP', text_font, "cyan", c.SCREEN_WIDTH + 10, 240)
        if xp_upgrade_button.draw(screen):
          if selected_turret.xp >= xp_cost:
            selected_turret.xp -= xp_cost  # XP is spent, like gold
            selected_turret.upgrade()
  else:
    pg.draw.rect(screen, "dodgerblue", (200, 200, 400, 200), border_radius = 30)
    if game_outcome == -1:
      draw_text("GAME OVER", large_font, "grey0", 310, 230)
    elif game_outcome == 1:
      draw_text("YOU WIN!", large_font, "grey0", 315, 230)
    #restart level
    if restart_button.draw(screen):
      game_over = False
      level_started = False
      placing_turrets = False
      selected_turret = None
      last_enemy_spawn = pg.time.get_ticks()
      #RB: make a brand new world to reset level, health, money and enemy counts back to the start
      world = World(world_data, map_image)
      world.process_data()
      world.process_enemies()
      #empty groups
      enemy_group.empty()
      turret_group.empty()

  #event handler
  for event in pg.event.get():
    #quit program
    if event.type == pg.QUIT:
      run = False
    #mouse click
    if event.type == pg.MOUSEBUTTONDOWN and event.button == 1: #Checks if a left click was pressed - A
      mouse_pos = pg.mouse.get_pos()
      #check if mouse is on the game area
      if mouse_pos[0] < c.SCREEN_WIDTH and mouse_pos[1] < c.SCREEN_HEIGHT: #Any time you click the mouse and that click is inside the game window - A
        #clear selected turrets, run every time you click anywhere on the map - A
        selected_turret = None
        clear_selection() #Unhilights any previously clicked turret so you start fresh on every map click - A
        if placing_turrets == True: #Checks if you are in placing mdode - A
          #check if there is enough money for a turret
          if world.money >= c.BUY_COST:
            create_turret(mouse_pos)
        else:
          selected_turret = select_turret(mouse_pos) #If not in placement mode, sees if you clicked on an existing turret and if you did, it's stored in selected_turret - A

  #update display
  pg.display.flip()

pg.quit()
