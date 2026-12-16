from typing import ClassVar
from test.bases import WorldTestBase
from worlds.turok2 import Turok2World
from dataclasses import dataclass

class Turok2LevelMixin:
    level_to_exclude: ClassVar[int]

    LEVEL_NUMBER_TO_NAME: dict[int, str] = {
        1: "Port of Adia",
        2: "River of Souls",
        3: "Death Marshes",
        4: "Lair of the Blind Ones",
        5: "Hive of the Mantids",
        6: "Primagen's Lightship"
    }

    @classmethod
    def get_excluded_levels(cls) -> list[str]:
        excluded_levels = []
        if cls.level_to_exclude != 0:
            excluded_levels = [cls.LEVEL_NUMBER_TO_NAME[cls.level_to_exclude]]
        return excluded_levels

class Turok2TestBase(WorldTestBase):
    game = "Turok 2"
    world = Turok2World

class Turok2TalismanTestBase(Turok2LevelMixin, WorldTestBase):
    game = "Turok 2"
    world = Turok2World

    @dataclass
    class TalismanLocationData:
        vanilla_item: str
        level: int

    # TODO: refactor - key by level number and include the feather location too so we can check that
    TALISMAN_LOCATION_DATA: dict[str, TalismanLocationData] = {
        "[2-8] Talisman - Leap of Faith": TalismanLocationData("Leap of Faith", 2),
        "[3-6] Talisman - Breath of Life": TalismanLocationData("Breath of Life", 3),
        "[4-2] Talisman - Heart of Fire": TalismanLocationData("Heart of Fire", 4),
        "[5-6] Talisman - Whispers": TalismanLocationData("Whispers", 5),
        "[6-4b] Talisman - Eye of Truth": TalismanLocationData("Eye of Truth", 6)
    }

    def assert_talisman_is_vanilla(self, level_to_exclude: int) -> None:
        """
        Tests that the locations all contain the vanilla talismans.
        Any levels that are excluded should not have their matching locations.
        """
        for talisman_location, talisman_data in self.TALISMAN_LOCATION_DATA.items():
            if level_to_exclude == talisman_data.level:
                self.assertRaises(KeyError, self.world.get_location, talisman_location)
            else:
                test_loc = self.world.get_location(talisman_location)
                self.assertEqual(test_loc.item.name, talisman_data.vanilla_item)

    def assert_talisman_is_shuffled(self, level_to_exclude: int) -> None:
        """
        Tests that the locations are any of the talismans.
        Any levels that are excluded should not have their matching locations.
        """
        talismans = [talisman_data.vanilla_item for talisman_data in self.TALISMAN_LOCATION_DATA.values()]
        for talisman_location, talisman_data in self.TALISMAN_LOCATION_DATA.items():
            if level_to_exclude == talisman_data.level:
                self.assertRaises(KeyError, self.world.get_location, talisman_location)
            else:
                test_loc = self.world.get_location(talisman_location)
                self.assertIn(test_loc.item.name, talismans)

    def assert_talisman_requires_feather(self, level_to_exclude: int) -> None:
        """
        Tests that the locations all require the appropriate eagle feather.
        Any levels that are excluded should not have their matching locations.
        """
        for talisman_location, talisman_data in self.TALISMAN_LOCATION_DATA.items():
            if level_to_exclude == talisman_data.level:
                self.assertRaises(KeyError, self.world.get_location, talisman_location)
            else:
                self.assertAccessDependency([talisman_location], [[f"Level {talisman_data.level} Eagle Feather"]])