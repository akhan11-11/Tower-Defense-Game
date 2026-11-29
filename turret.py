import pygame as pg
import math
import constants as c
from turret_data import TURRET_DATA

#inherits from sprite class
class Turret(pg.sprite.Sprite):
  #Constructor class, whenever a new turret is created this runs and helps initialize all of its properties.
  def __init__(self, sprite_sheets, tile_x, tile_y, shot_fx):
    pg.sprite.Sprite.__init__(self)
    self.upgrade_level = 1 # Starts at level 1
    self.range = TURRET_DATA[self.upgrade_level - 1].get("range") #Uses the turret data file to initialize how far it can initially shoot. Since the first level is one, it will access the first dictionary in TURRET_DATA (index 0).
    self.cooldown = TURRET_DATA[self.upgrade_level - 1].get("cooldown") #Same process as above but done to determine its cooldown.
    self.last_shot = pg.time.get_ticks() #Calculates the in game time when the turret last fired
    self.selected = False #Indicated if the player selected the turret. Default to false
    self.target = None #Stores the enemy the current is targeting. Initially no target.

    #position variables
    #Store which grid tile the turret is occupying
    self.tile_x = tile_x
    self.tile_y = tile_y
    #calculate center coordinates and actual coordinates of the turret. Adding the 0.5 ensures turrets appear in the center of their grid point.
    self.x = (self.tile_x + 0.5) * c.TILE_SIZE
    self.y = (self.tile_y + 0.5) * c.TILE_SIZE
    #shot sound effect
    self.shot_fx = shot_fx

    #animation variables
    self.sprite_sheets = sprite_sheets #Stores the available turret sprite sheets
    self.animation_list = self.load_images(self.sprite_sheets[self.upgrade_level - 1])
    self.frame_index = 0 #Determines which animation frame is being displayed
    self.update_time = pg.time.get_ticks() #Records when the animation was last updated

    #update image
    self.angle = 90 #Sets initial rotation
    self.original_image = self.animation_list[self.frame_index] #Gets first animation frame
    self.image = pg.transform.rotate(self.original_image, self.angle) #Rotates that first image
    self.rect = self.image.get_rect() #Creates a rectangle that represents the image's position and dimensions
    self.rect.center = (self.x, self.y) #Positions that rectangle at the turret's coordinates

    #create transparent circle showing range
    self.range_image = pg.Surface((self.range * 2, self.range * 2)) #Creates a square surface, multiply range by 2 since its a radius.
    self.range_image.fill((0, 0, 0)) #Surface filled with colour black (numbers are RGB values)
    self.range_image.set_colorkey((0, 0, 0)) #Makes the colour black transparent
    pg.draw.circle(self.range_image, "grey100", (self.range, self.range), self.range) #Draws a grey circle. Arguments are the surface its being drawn on, colour, centre, and radius.
    self.range_image.set_alpha(100) #Makes image transparent
    self.range_rect = self.range_image.get_rect()
    self.range_rect.center = self.rect.center #Positions the range circle around the turret's rectangle (so around the turret).

  def load_images(self, sprite_sheet):
    #extract images from spritesheet
    size = sprite_sheet.get_height() #gets the height of the sprite sheet
    animation_list = [] #creates an empty list to store the individual frames
    for x in range(c.ANIMATION_STEPS): #loop runs 8 times. Each time it runs, it extracts a different section from an existing image.
      temp_img = sprite_sheet.subsurface(x * size, 0, size, size) #extracts a smaller rectangular section from an existing image
      animation_list.append(temp_img) #Adds each extracted image to the list
    return animation_list #returns the list with all the animation frames

  def update(self, enemy_group, world):
    #if target picked, play firing animation
    if self.target:
      self.play_animation()
    else:
      #search for new target once turret has cooled down
      if pg.time.get_ticks() - self.last_shot > (self.cooldown / world.game_speed): #Calculates difference between current game time and time since turret last fired. Once it is bigger than the cooldown/gamespeed, another enemy can be targeted.
        self.pick_target(enemy_group)

  def pick_target(self, enemy_group):
    #find an enemy to target
    x_dist = 0
    y_dist = 0
    #check distance to each enemy to see if it is in range
    for enemy in enemy_group: #loops through every enemy in the enemy_group
      if enemy.health > 0:
        x_dist = enemy.pos[0] - self.x #Calculates horizontal distance between turret and enemy
        y_dist = enemy.pos[1] - self.y #Calculates vertical distance between turret and enemy
        dist = math.sqrt(x_dist ** 2 + y_dist ** 2) #Uses pythagorean theorem to find overall distance
        if dist < self.range: #if the distance is smaller than the turret's range, it can be targeted
          self.target = enemy #stores enemy currently being targeted
          self.angle = math.degrees(math.atan2(-y_dist, x_dist)) #Finds angle between turret and enemy. Needs this so turret can rotate to enemy
          #damage enemy
          self.target.health -= c.DAMAGE
          #play sound effect
          self.shot_fx.play()
          break #Breaks loop if a turret has already found an enemy and fired, doesn't keep searching.

  def play_animation(self):
    #update image
    self.original_image = self.animation_list[self.frame_index]
    #check if enough time has passed since the last update
    if pg.time.get_ticks() - self.update_time > c.ANIMATION_DELAY:
      self.update_time = pg.time.get_ticks()
      self.frame_index += 1
      #check if the animation has finished and reset to idle
      if self.frame_index >= len(self.animation_list):
        self.frame_index = 0
        #record completed time and clear target so cooldown can begin
        self.last_shot = pg.time.get_ticks()
        self.target = None

  def upgrade(self): #Changes different values when turret is upgraded.
    self.upgrade_level += 1
    self.range = TURRET_DATA[self.upgrade_level - 1].get("range")
    self.cooldown = TURRET_DATA[self.upgrade_level - 1].get("cooldown")
    #upgrade turret image
    self.animation_list = self.load_images(self.sprite_sheets[self.upgrade_level - 1])
    self.original_image = self.animation_list[self.frame_index]

    #upgrade range circle
    self.range_image = pg.Surface((self.range * 2, self.range * 2))
    self.range_image.fill((0, 0, 0))
    self.range_image.set_colorkey((0, 0, 0))
    pg.draw.circle(self.range_image, "grey100", (self.range, self.range), self.range)
    self.range_image.set_alpha(100)
    self.range_rect = self.range_image.get_rect()
    self.range_rect.center = self.rect.center

  def draw(self, surface):
    self.image = pg.transform.rotate(self.original_image, self.angle - 90) #Rotates turret based on angle calculated before. Subtract 90 to adjust for default angle of original turret sprite.
    self.rect = self.image.get_rect()
    self.rect.center = (self.x, self.y) #Creates a rectangle for the rotated image and keeps it centered.
    surface.blit(self.image, self.rect) #Actually draws the turret
    if self.selected: #Checks if turret is being selected. If yes, shows range circle.
      surface.blit(self.range_image, self.range_rect)