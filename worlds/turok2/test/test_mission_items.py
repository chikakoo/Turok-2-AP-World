from .bases import Turok2TestBase
from ..options import RandomizeMissionItems
from ..constants import *
from dataclasses import dataclass

class TestMissionItemsMixin:
    @dataclass
    class MissionItemsData:
        item: str
        locations: list[str]
        extra_count: int = 1

    MISSION_ITEMS_DATA: list[MissionItemsData] = [
        MissionItemsData(
            "Power Cell",
            [
                LOCATION_1_1_POWER_CELL,
                LOCATION_1_3_SINGLE_SHIP_POWER_CELL,
                LOCATION_1_3_TWO_SHIPS_POWER_CELL
            ]),
        MissionItemsData(
            "Gate Key",
            [
                LOCATION_2_4_RIGHT_GATE_KEY,
                LOCATION_2_4_LEFT_GATE_KEY
            ]),
        MissionItemsData(
            "Graveyard Key",
            [
                LOCATION_2_GY3_RIGHT_GRAVEYARD_KEY,
                LOCATION_2_GY3_LEFT_GRAVEYARD_KEY
            ]),
        MissionItemsData(
            "L3 Satchel Charge",
            [
                LOCATION_3_1_SATCHEL_CHARGE,
                LOCATION_3_4a_SATCHEL_CHARGE,
                LOCATION_3_6_SATCHEL_CHARGE
            ]),
        MissionItemsData(
            "L4 Satchel Charge",
            [
                LOCATION_4_4_SATCHEL_CHARGE,
                LOCATION_4_5_SATCHEL_CHARGE,
                LOCATION_4_8a_SATCHEL_CHARGE
            ]),
        MissionItemsData(
            "Cave Door Key",
            [
                LOCATION_4_1_CAVE_DOOR_KEY,
                LOCATION_4_3_CAVE_DOOR_KEY,
                LOCATION_4_4_CAVE_DOOR_KEY,
                LOCATION_4_V2_CAVE_DOOR_KEY,
                LOCATION_4_8a_CAVE_DOOR_KEY,
                LOCATION_4_V3_LEFT_CAVE_DOOR_KEY,
                LOCATION_4_V3_RIGHT_CAVE_DOOR_KEY
            ],
            extra_count=2),
        MissionItemsData(
            "L5 Satchel Charge",
            [
                LOCATION_5_9_PILLAR_SATCHEL_CHARGE,
                LOCATION_5_9_EXIT_1_SATCHEL_CHARGE,
                LOCATION_5_9_EXIT_2_SATCHEL_CHARGE,
                LOCATION_5_9_CATWALKS_SATCHEL_CHARGE
            ]),
        MissionItemsData(
            "Ion Capacitor",
            [
                LOCATION_6_1_FAN_CAPACITOR,
                LOCATION_6_1_CATWALKS_1_CAPACITOR,
                LOCATION_6_1_CATWALKS_2_CAPACITOR,
                LOCATION_6_1_WHISPERS_CAPACITOR,
                LOCATION_6_2a_FANS_CAPACITOR,
                LOCATION_6_2a_AFTER_SEWERS,
                LOCATION_6_2b_TIMED_DOOR_1_CAPACITOR,
                LOCATION_6_2b_TIMED_DOOR_2_CAPACITOR,
                LOCATION_6_3a_LASER_CAPACITOR,
                LOCATION_6_3a_DOOR_TRAP_CAPACITOR,
                LOCATION_6_3b_TIMED_ROOM_1_CAPACITOR,
                LOCATION_6_3b_TIMED_ROOM_2_CAPACITOR,
                LOCATION_6_4a_CAPACITOR,
                LOCATION_6_4b_CAPACITOR,
                LOCATION_6_4c_CAPACITOR,
                LOCATION_6_4d_CAPACITOR
            ],
            extra_count=4),
        MissionItemsData(
            "Blue Laser Cell",
            [
                LOCATION_6_4c_BLUE_LASER_CELL_1,
                LOCATION_6_4c_BLUE_LASER_CELL_2,
                LOCATION_6_4d_BLUE_LASER_CELL_1,
                LOCATION_6_4d_BLUE_LASER_CELL_2
            ],
            extra_count=0),
        MissionItemsData(
            "Red Laser Cell",
            [
                LOCATION_6_4_FORK_RED_LASER_CELL_1,
                LOCATION_6_4_FORK_RED_LASER_CELL_2,
                LOCATION_6_4_GENERATOR_RED_LASER_CELL_1,
                LOCATION_6_4_GENERATOR_RED_LASER_CELL_2
            ],
            extra_count=0)
    ]

class TestRandomMissionItemsOff(TestMissionItemsMixin, Turok2TestBase):
    """ Tests when mission items are not randomized. """
    options = {
        "excluded_levels": [],
        "randomize_mission_items": RandomizeMissionItems.option_off
    }

    def test_mission_item_locations_vanilla(self):
        for data in self.MISSION_ITEMS_DATA:
            for location in data.locations:
                self.assert_location_has_item(location, data.item)

    def test_mission_items_not_in_pool(self):
        for data in self.MISSION_ITEMS_DATA:
            self.assert_item_not_in_pool(data.item)

class TestRandomMissionItemsOn(TestMissionItemsMixin, Turok2TestBase):
    """ Tests when mission items are randomized. """
    options = {
        "excluded_levels": [],
        "randomize_mission_items": RandomizeMissionItems.option_on
    }

    def test_mission_items_in_pool(self):
        for data in self.MISSION_ITEMS_DATA:
            self.assert_item_in_pool(data.item, len(data.locations))

class TestRandomMissionItemsOnExtraItems(TestMissionItemsMixin, Turok2TestBase):
    """ Tests when mission items are randomized with extra items in the pool. """
    options = {
        "excluded_levels": [],
        "randomize_mission_items": RandomizeMissionItems.option_on_extra_items
    }

    def test_mission_items_in_pool_with_extras(self):
        for data in self.MISSION_ITEMS_DATA:
            self.assert_item_in_pool(data.item, len(data.locations) + data.extra_count)

class TestRandomMissionItemsOnLocal(TestMissionItemsMixin, Turok2TestBase):
    """ Tests when mission items are randomized with extra items in the pool. """
    options = {
        "excluded_levels": [],
        "randomize_mission_items": RandomizeMissionItems.option_on_local
    }

    def test_mission_items_in_pool_and_local(self):
        for data in self.MISSION_ITEMS_DATA:
            self.assert_item_in_pool(data.item, len(data.locations))
            self.assertIn(data.item, self.world.options.local_items.value)