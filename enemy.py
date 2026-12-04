# The pygame library was imported and renamed to pg to make its functions easier to access. [LG]
import pygame as pg

# Vector2 was imported from pygame.math to represent two-dimensional positions and directions.
# It also allowed mathematical operations such as addition, subtraction, and calculating distances. [LG]
from pygame.math import Vector2

# The math module was imported to provide mathematical functions used to calculate rotation angles. [LG]
import math

# The constants file was imported as c to access shared game values, including the reward for killing enemies. [LG]
import constants as c

# ENEMY_DATA was imported from enemy_data.py to retrieve the health and speed of each enemy type. [LG]
from enemy_data import ENEMY_DATA

# An Enemy class was created to define the attributes and behaviours of individual enemies.
# The class inherited from Pygame's Sprite class to allow enemies to be managed as sprites. [LG]
class Enemy(pg.sprite.Sprite):

  # The constructor was defined to initialize each enemy when an Enemy object was created.
  # It received the enemy type, the list of waypoints, and the available enemy images. [LG]
  def __init__(self, enemy_type, waypoints, images):

    # The parent Sprite class was initialized to provide the enemy with Pygame sprite functionality. [LG]
    pg.sprite.Sprite.__init__(self)

    # The list of waypoints was stored to determine the path the enemy followed. [LG]
    self.waypoints = waypoints

    # The enemy's starting position was set to the first waypoint in the list.
    # Index [0] accessed the first element, and Vector2 converted its coordinates into a vector
    # so mathematical calculations could be performed on the position. [LG]
    self.pos = Vector2(self.waypoints[0])

    # The target waypoint was initialized to index 1 because the enemy started at waypoint 0
    # and needed to travel towards the next waypoint in the list. [LG]
    self.target_waypoint = 1

    # The enemy's starting health was retrieved from the ENEMY_DATA dictionary.
    # .get(enemy_type) searched for the dictionary associated with the selected enemy type.
    # ["health"] then accessed the health value inside that dictionary.
    # For example, a strong enemy was assigned 20 health. [LG]
    self.health = ENEMY_DATA.get(enemy_type)["health"]

    # The enemy's movement speed was retrieved from the ENEMY_DATA dictionary.
    # ["speed"] accessed the speed value associated with the selected enemy type.
    # For example, a strong enemy was assigned a speed of 4. [LG]
    self.speed = ENEMY_DATA.get(enemy_type)["speed"]

    # The initial rotation angle was set to 0 degrees so the enemy image started without rotation. [LG]
    self.angle = 0

    # The original image corresponding to the enemy type was retrieved from the images dictionary.
    # .get(enemy_type) searched for the image using the enemy type as its key.
    # The original image was stored separately so rotations could always be applied to the original. [LG]
    self.original_image = images.get(enemy_type)

    # The original enemy image was rotated according to the current angle using Pygame's rotate function.
    # Since the initial angle was 0, the image initially remained unchanged. [LG]
    self.image = pg.transform.rotate(self.original_image, self.angle)

    # A rectangular boundary was created around the enemy image using get_rect().
    # This rectangle was used by Pygame for positioning and collision detection. [LG]
    self.rect = self.image.get_rect()

    # The center of the rectangle was positioned at the enemy's starting coordinates.
    # This ensured that the enemy appeared at the correct location on the game screen. [LG]
    self.rect.center = self.pos


  # An update method was created to manage the enemy's behaviour during each game update.
  # It called the movement, rotation, and health-checking methods in sequence. [LG]
  def update(self, world):

    # The move method was called to calculate and update the enemy's position along the path. [LG]
    self.move(world)

    # The rotate method was called to make the enemy image face its direction of movement. [LG]
    self.rotate()

    # The check_alive method was called to determine whether the enemy had been defeated. [LG]
    self.check_alive(world)

  # A move method was created to control how enemies travelled between the waypoints. [LG]
  def move(self, world):

    # The target waypoint index was compared with the total number of waypoints.
    # len(self.waypoints) returned the total number of elements in the waypoint list.
    # This determined whether another waypoint remained for the enemy to reach. [LG]
    if self.target_waypoint < len(self.waypoints):

      # The coordinates of the next waypoint were retrieved using the target waypoint index.
      # Vector2 converted these coordinates into a vector to allow mathematical calculations. [LG]
      self.target = Vector2(self.waypoints[self.target_waypoint])

      # The movement vector was calculated by subtracting the current position from the target position.
      # The resulting vector contained the horizontal and vertical distances between the enemy
      # and its destination, which also determined the direction of movement. [LG]
      self.movement = self.target - self.pos

    else:
      #enemy has reached the end of the path
      # The enemy was removed from the game because it had reached the end of its path.
      # self.kill() removed the enemy from its Pygame sprite group. [LG]
      self.kill()
      # The player's remaining health was decreased by 1 because an enemy had escaped. [LG]
      world.health -= 1
      # The missed enemy counter was increased by 1 to track how many enemies had escaped. [LG]
      world.missed_enemies += 1

    # The remaining distance between the enemy and its target waypoint was calculated.
    # The .length() method calculated the magnitude of the movement vector using the Pythagorean theorem:
    # the square root of the horizontal component squared plus the vertical component squared. [LG]
    #calculate distance to target
    dist = self.movement.length()

    # The remaining distance was compared with the enemy's movement speed multiplied by game speed.
    # self.speed represented the enemy's movement speed, while world.game_speed acted as a speed multiplier.
    # This determined whether the enemy could reach the waypoint during the current update. [LG]
    #check if remaining distance is greater than the enemy speed
    if dist >= (self.speed * world.game_speed):

      # The movement vector was normalized using .normalize(), which converted it into a unit vector
      # with a length of 1 while maintaining its original direction.
      # It was multiplied by the enemy's adjusted speed to determine how far the enemy should move.
      # The result was added to the current position using += to update the enemy's coordinates. [LG]
      self.pos += self.movement.normalize() * (self.speed * world.game_speed)
    else:

      # The remaining distance was checked to ensure it was not equal to zero.
      # This prevented the program from attempting to normalize a zero-length vector. [LG]
      if dist != 0:

        # The movement vector was normalized to obtain its direction.
        # It was then multiplied by the remaining distance to calculate the exact movement required.
        # This allowed the enemy to reach the waypoint without travelling past it. [LG]
        self.pos += self.movement.normalize() * dist

      # The target waypoint index was increased by 1 using +=.
      # This directed the enemy towards the following waypoint during the next update. [LG]
      self.target_waypoint += 1

  # A rotate method was created to make the enemy image face its direction of movement. [LG]
  def rotate(self):

    # The direction vector between the enemy's current position and its next target was calculated.
    # Subtracting the current position from the target provided the direction of movement. [LG]
    #calculate distance to next waypoint
    dist = self.target - self.pos

    # The angle of the movement vector was calculated using math.atan2().
    # dist[0] accessed the horizontal component, while dist[1] accessed the vertical component.
    # atan2() used both components to determine the correct angle in radians.
    # The negative sign was applied to the vertical component because Pygame's screen coordinates
    # increase downwards, unlike the standard mathematical coordinate system.
    # math.degrees() converted the calculated angle from radians into degrees. [LG]
    #use distance to calculate angle
    self.angle = math.degrees(math.atan2(-dist[1], dist[0]))

    # The original enemy image was rotated using the newly calculated angle.
    # This allowed the image to face the direction in which the enemy was travelling. [LG]
    #rotate image and update rectangle
    self.image = pg.transform.rotate(self.original_image, self.angle)

    # The rectangular boundary was recalculated because rotating an image could change its dimensions.
    # get_rect() created a new rectangle based on the rotated image. [LG]
    self.rect = self.image.get_rect()

    # The centre of the rotated image was positioned at the enemy's current coordinates.
    # This prevented the enemy from appearing to move when its image was rotated. [LG]
    self.rect.center = self.pos

  # A check_alive method was created to determine whether an enemy had been defeated. [LG]
  def check_alive(self, world):
    # The enemy's health was checked to determine whether it had reached zero or below.
    # The <= operator checked whether the health was less than or equal to zero. [LG]
    if self.health <= 0:
      # The total number of enemies defeated was increased by 1 using +=. [LG]
      world.killed_enemies += 1
      # The player's money was increased by the kill reward stored in the constants file.
      # c.KILL_REWARD accessed the reward value using the imported constants module. [LG]
      world.money += c.KILL_REWARD
      # The defeated enemy was removed from the sprite group using self.kill(). [LG]
      self.kill()





