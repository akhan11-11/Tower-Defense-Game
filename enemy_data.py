# A list called ENEMY_SPAWN_DATA was created to store the number of enemies
# of each type that appeared in each wave.
# Each element of the list was a dictionary representing one wave.
# The dictionaries contained four keys: weak, medium, strong, and elite.
# Their corresponding values determined how many enemies of each type were spawned. [LG]
ENEMY_SPAWN_DATA = [
  {
#Wave 1: Spawn 15 weak enemies and no medium, strong, or elite enemies. [LG]
    #1
    "weak": 15,
    "medium": 0,
    "strong": 0,
    "elite": 0
  },
  {
#Wave 2: Spawn 30 weak enemies and no other enemy types.[LG]
    #2
    "weak": 30,
    "medium": 0,
    "strong": 0,
    "elite": 0
  },
  {
    #3
    #Wave 3: Spawn 20 weak enemies and 5 medium enemies.
    "weak": 20,
    "medium": 5,
    "strong": 0,
    "elite": 0
  },
  {
    #Wave 4: Spawn 30 weak enemies and 15 medium enemies.
    #4
    "weak": 30,
    "medium": 15,
    "strong": 0,
    "elite": 0
  },
  {
    #Wave 5: Spawn 5 weak enemies and 20 medium enemies.
    #5
    "weak": 5,
    "medium": 20,
    "strong": 0,
    "elite": 0
  },
  {

    #Wave 6: Spawn 15 weak, 15 medium, and 4 strong enemies.
    #6
    "weak": 15,
    "medium": 15,
    "strong": 4,
    "elite": 0
  },
  {
    #Wave 7: Spawn 20 weak, 25 medium, and 5 strong enemies.
    #7
    "weak": 20,
    "medium": 25,
    "strong": 5,
    "elite": 0
  },
  {
    #8
    #Wave 8: Spawn 10 weak, 20 medium, and 15 strong enemies.
    "weak": 10,
    "medium": 20,
    "strong": 15,
    "elite": 0
  },
  {
    #Wave 9: Spawn 15 weak, 10 medium, and 5 strong enemies.
    #9
    "weak": 15,
    "medium": 10,
    "strong": 5,
    "elite": 0
  },
  {
    #Wave 10: Spawn 100 medium enemies and no other enemy types.
    #10
    "weak": 0,
    "medium": 100,
    "strong": 0,
    "elite": 0
  },
  {
    #Wave 11: Spawn 5 weak, 10 medium, 12 strong, and 2 elite enemies.
    #11
    "weak": 5,
    "medium": 10,
    "strong": 12,
    "elite": 2
  },
  {
    #Wave 12: Spawn 15 medium, 10 strong, and 5 elite enemies.
    #12
    "weak": 0,
    "medium": 15,
    "strong": 10,
    "elite": 5
  },
  {
    #Wave 13: Spawn 20 weak, 25 strong, and 10 elite enemies.
    #13
    "weak": 20,
    "medium": 0,
    "strong": 25,
    "elite": 10
  },
  {

    #Wave 14: Spawn 15 enemies of each of the four types.
    #14
    "weak": 15,
    "medium": 15,
    "strong": 15,
    "elite": 15
  },
    {
    #Wave 15: Spawn 25 enemies of each of the four types.
    #15
    "weak": 25,
    "medium": 25,
    "strong": 25,
    "elite": 25
  }
]
# A dictionary called ENEMY_DATA was created to store the starting health
# and movement speed associated with each enemy type.
# Each enemy type was used as a key, with another dictionary containing its characteristics.
# This allowed the program to retrieve enemy information without repeatedly writing the values
# directly inside the Enemy class. [LG]
ENEMY_DATA = {
  #The chracteristics of a weak enemy are being defined.
    "weak": {
      # Weak enemies were assigned a starting health of 10.
      # This represented the amount of damage they could receive before being defeated. [LG]
    "health": 10,
      # Weak enemies were assigned a movement speed of 2.
      # This determined their movement distance during each game update,
      # before accounting for the game speed multiplier. [LG]
    "speed": 2
  },
  # A nested dictionary was created for medium enemies. [LG]
    "medium": {
      # Medium enemies were assigned a starting health of 15. [LG]
    "health": 15,
      # Medium enemies were assigned a movement speed of 3. [LG]
    "speed": 3
  },
  # A nested dictionary was created for strong enemies. [LG]
    "strong": {
      # Strong enemies were assigned a starting health of 20. [LG]
    "health": 20,
      # Strong enemies were assigned a movement speed of 4. [LG]
    "speed": 4
  },
  # A nested dictionary was created for elite enemies. [LG]
    "elite": {
      # Elite enemies were assigned a starting health of 30. [LG]
    "health": 30,
      # Elite enemies were assigned a movement speed of 6. [LG]
    "speed": 6
  }
}