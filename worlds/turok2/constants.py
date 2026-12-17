"""
Contains constants for levels and locations that will be specifically referenced.
"""

# Levels
LEVEL_PORT_OF_ADIA = "Port of Adia"
LEVEL_RIVER_OF_SOULS = "River of Souls"
LEVEL_DEATH_MARSHES = "Death Marshes"
LEVEL_LAIR_OF_THE_BLIND_ONES = "Lair of the Blind Ones"
LEVEL_HIVE_OF_THE_MANTIDS = "Hive of the Mantids"
LEVEL_PRIMAGENS_LIGHTSHIP = "Primagen's Lightship"

LEVEL_NUMBER_TO_NAME: dict[int, str] = {
    1: LEVEL_PORT_OF_ADIA,
    2: LEVEL_RIVER_OF_SOULS,
    3: LEVEL_DEATH_MARSHES,
    4: LEVEL_LAIR_OF_THE_BLIND_ONES,
    5: LEVEL_HIVE_OF_THE_MANTIDS,
    6: LEVEL_PRIMAGENS_LIGHTSHIP
}

# Primagen keys
LOCATION_PRIMAGEN_KEY_1 = "[1-4] Primagen Key Leap - Primagen Key"
LOCATION_PRIMAGEN_KEY_2 = "[2-8] Primagen Key River Leaps - Primagen Key"
LOCATION_PRIMAGEN_KEY_3 = "[3-3] Primagen Key - Primagen Key"
LOCATION_PRIMAGEN_KEY_4 = "[4-1] Primagen Key - Primagen Key"
LOCATION_PRIMAGEN_KEY_5 = "[5-10] Eye of Truth Path - Primagen Key"
LOCATION_PRIMAGEN_KEY_6 = "[6-Hub] Center - Primagen Key"

# Talismans and feathers
LOCATION_LEAP_OF_FAITH = "[2-8] Talisman - Leap of Faith"
LOCATION_BREATH_OF_LIFE = "[3-6] Talisman - Breath of Life"
LOCATION_HEART_OF_FIRE = "[4-2] Talisman - Heart of Fire"
LOCATION_WHISPERS = "[5-6] Talisman - Whispers"
LOCATION_EYE_OF_TRUTH = "[6-4b] Talisman - Eye of Truth"

LOCATION_LEVEL_2_FEATHER = "[2-8] Feather Ledge - Eagle Feather"
LOCATION_LEVEL_3_FEATHER = "[3-6] Talisman Portal Wall - Eagle Feather"
LOCATION_LEVEL_4_FEATHER = "[4-4] Top - Eagle Feather"
LOCATION_LEVEL_5_FEATHER = "[5-6] Feather - Eagle Feather"
LOCATION_LEVEL_6_FEATHER = "[6-4c] Outer Path - Eagle Feather"

# Mission items
LOCATION_1_1_POWER_CELL = "[1-1] Inside - Power Cell"
LOCATION_1_3_SINGLE_SHIP_POWER_CELL = "[1-3] Single Ship - Power Cell"
LOCATION_1_3_TWO_SHIPS_POWER_CELL = "[1-3] Two Ships - Power Cell"

LOCATION_2_4_RIGHT_GATE_KEY = "[2-4] Outside Gate Key Door - Right Gate Key"
LOCATION_2_4_LEFT_GATE_KEY = "[2-4] Outside Gate Key Door - Left Gate Key"
LOCATION_2_GY3_RIGHT_GRAVEYARD_KEY = "[2-GY3] Area 3 - Right Graveyard Key"
LOCATION_2_GY3_LEFT_GRAVEYARD_KEY = "[2-GY3] Area 3 - Left Graveyard Key"

LOCATION_3_1_SATCHEL_CHARGE = "[3-1] Prisoner - Satchel Charge"
LOCATION_3_4a_SATCHEL_CHARGE = "[3-4a] Ammo Storage - Satchel Charge"
LOCATION_3_6_SATCHEL_CHARGE = "[3-6] Talisman Portal Wall - Satchel Charge on Cell"

LOCATION_4_4_SATCHEL_CHARGE = "[4-4] Water Bridges - Satchel Charge on Platform"
LOCATION_4_5_SATCHEL_CHARGE = "[4-5] Water Room 3 - Satchel Charge in Tunnel"
LOCATION_4_8a_SATCHEL_CHARGE = "[4-8a] After Level Key Trap - Satchel Charge"

LOCATION_4_1_CAVE_DOOR_KEY = "[4-1] Whispers Drop - Cave Door Key"
LOCATION_4_3_CAVE_DOOR_KEY = "[4-3] Water Path - Cave Door Key"
LOCATION_4_4_CAVE_DOOR_KEY = "[4-4] Switch on Platform - Cave Door Key"
LOCATION_4_V2_CAVE_DOOR_KEY = "[4-V2] Above Vent - Cave Door Key"
LOCATION_4_8a_CAVE_DOOR_KEY = "[4-8a] Blue Cave Door Key Path - Cave Door Key"
LOCATION_4_V3_LEFT_CAVE_DOOR_KEY = "[4-V3] Huts Left - Cave Door Key"
LOCATION_4_V3_RIGHT_CAVE_DOOR_KEY = "[4-V3] Huts Right - Cave Door Key"

LOCATION_4_1_UNLOCK_CAVE_DOOR = "[4-1] Whispers Drop - Unlock Cave Door"
LOCATION_4_3_UNLOCK_CAVE_DOOR = "[4-3] Cave Door - Unlock Cave Door"
LOCATION_4_V1_UNLOCK_CAVE_DOOR = "[4-V1] Start - Unlock Cave Door"
LOCATION_4_6a_UNLOCK_CAVE_DOOR = "[4-6a] Start - Unlock Cave Door"
LOCATION_4_8a_UNLOCK_CAVE_DOOR = "[4-8a] Blue Cave Ledges 2 - Unlock Cave Door"
LOCATION_4_V3_LEFT_UNLOCK_CAVE_DOOR = "[4-V3] At Cave Door - Unlock Cave Door Left"
LOCATION_4_V3_RIGHT_UNLOCK_CAVE_DOOR = "[4-V3] At Cave Door - Unlock Cave Door Right"

LOCATION_5_9_PILLAR_SATCHEL_CHARGE = "[5-9] Exit Room Ground - Satchel Charge Behind Pillar"
LOCATION_5_9_EXIT_1_SATCHEL_CHARGE = "[5-9] Exit Room Ground - Satchel Charge by Exit 1"
LOCATION_5_9_EXIT_2_SATCHEL_CHARGE = "[5-9] Exit Room Ground - Satchel Charge by Exit 2"
LOCATION_5_9_CATWALKS_SATCHEL_CHARGE = "[5-9] Exit Room Water Warp Catwalks - Satchel Charge"

LOCATION_6_1_FAN_CAPACITOR = "[6-1] Fan - Ion Capacitor"
LOCATION_6_1_CATWALKS_1_CAPACITOR = "[6-1] Catwalks - Ion Capacitor 1"
LOCATION_6_1_CATWALKS_2_CAPACITOR = "[6-1] Catwalks - Ion Capacitor 2"
LOCATION_6_1_WHISPERS_CAPACITOR = "[6-1] Whispers Jump - Ion Capacitor"
LOCATION_6_2a_FANS_CAPACITOR = "[6-2a] Laser Fans - Ion Capacitor"
LOCATION_6_2a_AFTER_SEWERS = "[6-2a] After Sewers - Ion Capacitor"
LOCATION_6_2b_TIMED_DOOR_1_CAPACITOR = "[6-2b] Laser Pit Timed Door - Ion Capacitor 1"
LOCATION_6_2b_TIMED_DOOR_2_CAPACITOR = "[6-2b] Laser Pit Timed Door - Ion Capacitor 2"
LOCATION_6_3a_LASER_CAPACITOR = "[6-3a] Laser - Ion Capacitor"
LOCATION_6_3a_DOOR_TRAP_CAPACITOR = "[6-3a] Door Trap - Ion Capacitor"
LOCATION_6_3b_TIMED_ROOM_1_CAPACITOR = "[6-3b] Timed Room 1 - Ion Capacitor"
LOCATION_6_3b_TIMED_ROOM_2_CAPACITOR = "[6-3b] Timed Room 2 - Ion Capacitor"
LOCATION_6_4a_CAPACITOR = "[6-4a] Switch Loop Back - Ion Capacitor"
LOCATION_6_4b_CAPACITOR = "[6-4b] Top - Ion Capacitor"
LOCATION_6_4c_CAPACITOR = "[6-4c] Outer Path - Ion Capacitor"
LOCATION_6_4d_CAPACITOR = "[6-4d] Generator - Ion Capacitor"

LOCATION_6_4c_BLUE_LASER_CELL_1 = "[6-4c] Center - Blue Laser Cell 1"
LOCATION_6_4c_BLUE_LASER_CELL_2 = "[6-4c] Center - Blue Laser Cell 2"
LOCATION_6_4d_BLUE_LASER_CELL_1 = "[6-4d] Left Fork - Blue Laser Cell 1"
LOCATION_6_4d_BLUE_LASER_CELL_2 = "[6-4d] Left Fork - Blue Laser Cell 2"

LOCATION_6_4_FORK_RED_LASER_CELL_1 = "[6-4d] Fork - Red Laser Cell 1"
LOCATION_6_4_FORK_RED_LASER_CELL_2 = "[6-4d] Fork - Red Laser Cell 2"
LOCATION_6_4_GENERATOR_RED_LASER_CELL_1 = "[6-4d] Generator - Red Laser Cell 1"
LOCATION_6_4_GENERATOR_RED_LASER_CELL_2 = "[6-4d] Generator - Red Laser Cell 2"

# Other locations
LOCATION_6_1_PRIMAGEN_KEY_SWITCH = "[6-1] Whispers - Primagen Key Switch"
LOCATION_6_2a_PRIMAGEN_KEY_SWITCH = "[6-2a] Eye of Truth - Primagen Key Switch"
LOCATION_6_3b_PRIMAGEN_KEY_SWITCH = "[6-3b] Leap - Primagen Key Switch"
LOCATION_6_4d_PRIMAGEN_KEY_SWITCH = "[6-4d] Generator in River - Primagen Key Switch"
