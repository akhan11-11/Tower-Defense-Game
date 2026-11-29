import pygame as pg

class Button(): ## This class exists to define base qualities for all buttons used in the main program -- G
  def __init__(self, x, y, image, single_click): ## When this constructor function is called its inputs correlate to the buttons qualities -- G
    self.image = image ##Gives the image - G
    self.rect = self.image.get_rect() ##Creates a rectangle that can be interacted with around the button - G
    self.rect.topleft = (x, y) ## Gives location of the button - G
    self.clicked = False ## If true the button is clicked-G
    self.single_click = single_click ## if single_click is false the button must be held-G

  def draw(self, surface): ##This function renders the button as an object when the blit object is used -G
    action = False ## Sets beginning state of the button -G
    #get mouse position
    pos = pg.mouse.get_pos() ##Gives x,y coordinates for the mouse position -G

    #check mouseover and clicked conditions
    if self.rect.collidepoint(pos): ##This is true when the mouse is hovering over the rectangle - G
      if pg.mouse.get_pressed()[0] == 1 and self.clicked == False: ## When you left-click the button it changes the action variable to True - G
        action = True
        #if button is a single click type, then set clicked to True
        if self.single_click: ## When the button is clicked the clicked attribute changes to true -- G
          self.clicked = True

    if pg.mouse.get_pressed()[0] == 0: ## The clicked attribute is false if the button is not clicked
      self.clicked = False

    #draw button on screen
    surface.blit(self.image, self.rect) ## This renders the buttons on the gui - G

    return action ## returns True if the button has been clicked/held function should be executed