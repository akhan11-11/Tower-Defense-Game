#Reid Brabazon -RB
import random
import constants as c
from enemy_data import ENEMY_SPAWN_DATA


#World.py holds the game state and does not run the game loop itself:
#the current level, player health and money, map data and enemy path(waypoints),
#and the list of enemies for the current waves


class World():
  #sets up the starting state for the new game
  def __init__(self, data, map_image):
    self.level = 1 #current level, this is used to pick
    #the enemy wave from ENEMY_SPAWN_DATA
    self.game_speed = 1 #Speed multiplier where 1 = normal
    self.health = c.HEALTH #players starting health, from constants
    self.money = c.MONEY #players starting money, from constants
    self.tile_map = [] #grid of tile numbers, filled in by process_data
    self.waypoints = [] #list of (x,y) points enemies follow along the path
    self.level_data = data #raw map data loaded from the level files
    self.image = map_image #background image of the map
    self.enemy_list = [] #shuffled list of enemy types for the current level
    self.spawned_enemies = 0 #how many enemies have spawned in so far
    self.killed_enemies = 0 #how many enemies the player has killed
    self.missed_enemies = 0 #how ,amu enemies reach the end ofthe path

  def process_data(self):
    #look through data to extract relevant info
    for layer in self.level_data["layers"]:
      if layer["name"] == "tilemap":
        #the tilemap layer holds the grid of tiles for the map
        self.tile_map = layer["data"]
      elif layer["name"] == "waypoints":
        #the waypoints layer holds the enemy path as a polyline objects
        for obj in layer["objects"]:
          waypoint_data = obj["polyline"]
          self.process_waypoints(waypoint_data)

  def process_waypoints(self, data):
    #iterate through waypoints to extract individual sets of x and y coordinates
    for point in data:
      temp_x = point.get("x")
      temp_y = point.get("y")
      #store each point as an (x, y ) tuples so enemies can move from point to point
      self.waypoints.append((temp_x, temp_y))

  def process_enemies(self):
    #get the enemy counts for the current level (levels start at 1, lists start at 0)
    enemies = ENEMY_SPAWN_DATA[self.level - 1]
    for enemy_type in enemies:
      #how many of this enemy type should appear this level
      enemies_to_spawn = enemies[enemy_type]
      for enemy in range(enemies_to_spawn):
        #add one entry per enemy so the list holds every enemy to spawn
        self.enemy_list.append(enemy_type)
    #randomize the list to shuffle the enemies
    random.shuffle(self.enemy_list)

  def check_level_complete(self):
    #the level is complete once every enemy has either been killed or reached the end
    if (self.killed_enemies + self.missed_enemies) == len(self.enemy_list):
      return True

  def reset_level(self):
    #reset enemy variables
    self.enemy_list = []
    self.spawned_enemies = 0
    self.killed_enemies = 0
    self.missed_enemies = 0

  def draw(self, surface):
    #draw the map image onto the screen at the top left corner
    #blit stands for block transfer, essentially copies an image onto another
    surface.blit(self.image, (0, 0))