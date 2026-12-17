import unittest
from typing import ClassVar
from test.bases import WorldTestBase
from .. import Turok2World
from ..constants import *
from dataclasses import dataclass

class Turok2LevelMixin:
    level_to_exclude: ClassVar[int]

    @classmethod
    def get_excluded_levels(cls) -> list[str]:
        excluded_levels = []
        if cls.level_to_exclude != 0:
            excluded_levels = [LEVEL_NUMBER_TO_NAME[cls.level_to_exclude]]
        return excluded_levels

class Turok2TestBase(WorldTestBase):
    game = "Turok 2"
    world = Turok2World
    run_default_tests = False

    def assert_item_in_pool(self, item: str, count: int=1) -> None:
        item_count = len(self.get_items_by_name(item))
        self.assertEqual(item_count, count, f"{item} has {item_count}/{count} expected items in the pool.")

    def assert_item_not_in_pool(self, item: str) -> None:
        self.assertFalse(self.get_items_by_name(item), f"{item} is in the item pool when it shouldn't be.")

    def assert_location_has_item(self, location_name: str, item: str) -> None:
        location = self.world.get_location(location_name)
        self.assertEqual(location.item.name, item, f"{location.item.name} does not contain the expected {item}")

class Turok2TalismanAndFeatherTestBase(Turok2LevelMixin, Turok2TestBase):
    @classmethod
    def setUpClass(cls) -> None:
        """ Sets up the excluded levels for each test. """
        if cls is Turok2TalismanAndFeatherTestBase:
            raise unittest.SkipTest("No running tests on Turok2TalismanAndFeatherTestBase import.")

        if hasattr(cls, "level_to_exclude"):
            cls.options["excluded_levels"] = cls.get_excluded_levels()

        super().setUpClass()

    @dataclass
    class TalismanAndFeatherLocationData:
        level: int
        talisman: str
        talisman_location: str
        feather_location: str

        @property
        def feather(self) -> str:
            return f"Level {self.level} Eagle Feather"

    TALISMAN_AND_FEATHER_LOCATION_DATA: list[TalismanAndFeatherLocationData] = [
        TalismanAndFeatherLocationData(2, "Leap of Faith", LOCATION_LEAP_OF_FAITH, LOCATION_LEVEL_2_FEATHER),
        TalismanAndFeatherLocationData(3, "Breath of Life", LOCATION_BREATH_OF_LIFE, LOCATION_LEVEL_3_FEATHER),
        TalismanAndFeatherLocationData(4, "Heart of Fire", LOCATION_HEART_OF_FIRE, LOCATION_LEVEL_4_FEATHER),
        TalismanAndFeatherLocationData(5, "Whispers", LOCATION_WHISPERS, LOCATION_LEVEL_5_FEATHER),
        TalismanAndFeatherLocationData(6, "Eye of Truth", LOCATION_EYE_OF_TRUTH, LOCATION_LEVEL_6_FEATHER)
    ]

    def assert_talisman_is_vanilla(self, level_to_exclude: int) -> None:
        """
        Tests that the locations all contain the vanilla talismans.
        Any levels that are excluded should not have their matching locations.
        """
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            if level_to_exclude == data.level:
                self.assertRaises(KeyError, self.world.get_location, data.talisman_location)
            else:
                self.assert_location_has_item(data.talisman_location, data.talisman)

    def assert_talisman_is_shuffled(self, level_to_exclude: int) -> None:
        """
        Tests that the locations are any of the talismans.
        Any levels that are excluded should not have their matching locations.
        """
        talismans = [data.talisman for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA]
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            if level_to_exclude == data.level:
                self.assertRaises(KeyError, self.world.get_location, data.talisman_location)
            else:
                test_loc = self.world.get_location(data.talisman_location)
                self.assertIn(test_loc.item.name, talismans, f"Expected a talisman, but got {test_loc.item.name}")

    def assert_talisman_requires_feather(self, level_to_exclude: int) -> None:
        """
        Tests that the locations all require the appropriate eagle feather.
        Any levels that are excluded should not have their matching locations.
        """
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            if level_to_exclude == data.level:
                self.assertRaises(KeyError, self.world.get_location, data.talisman_location)
            else:
                self.assertAccessDependency([data.talisman_location], [[f"Level {data.level} Eagle Feather"]])