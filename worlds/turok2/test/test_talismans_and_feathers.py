from .bases import Turok2TalismanAndFeatherTestBase
from ..options import RandomizeTalismans
from test.param import classvar_matrix

@classvar_matrix(level_to_exclude = range(0, 6))
class TestVanillaInPoolIfLevelExcludedTalismans(Turok2TalismanAndFeatherTestBase):
    """ Tests RandomizeTalismans.option_vanilla_in_pool_if_level_excluded """
    options = {
        "starting_levels": ["Random"],
        "randomize_talismans": RandomizeTalismans.option_vanilla_in_pool_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    def test_talisman_vanilla_in_pool_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman should be in its vanilla location"):
            self.assert_talisman_is_vanilla(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)

@classvar_matrix(level_to_exclude = range(0, 6))
class TestVanillaStartWithIfLevelExcludedTalismans(Turok2TalismanAndFeatherTestBase):
    """ Tests RandomizeTalismans.option_vanilla_in_pool_if_level_excluded """
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_vanilla_start_with_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    def test_talisman_vanilla_start_with_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman should be in its vanilla location"):
            self.assert_talisman_is_vanilla(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)
        with self.subTest("Should start with excluded level talismans"):
            for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
                if data.level == self.level_to_exclude:
                    self.assertTrue(self.count(data.talisman))
                else:
                    self.assertFalse(self.count(data.talisman))

@classvar_matrix(level_to_exclude = range(0, 6))
class TestShuffleInPoolIfLevelExcludedTalismans(Turok2TalismanAndFeatherTestBase):
    """ Tests RandomizeTalismans.option_shuffle_in_pool_if_level_excluded """
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_shuffle_in_pool_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    def test_talisman_shuffle_in_pool_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman location should contain a talisman"):
            self.assert_talisman_is_shuffled(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)

@classvar_matrix(level_to_exclude = range(0, 6))
class TestShuffleStartWithIfLevelExcludedTalismans(Turok2TalismanAndFeatherTestBase):
    """ Tests RandomizeTalismans.option_shuffle_start_with_if_level_excluded """
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_shuffle_start_with_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    def test_talisman_shuffle_start_with_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman location should contain a talisman"):
            self.assert_talisman_is_shuffled(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)
        with self.subTest("Should start with excluded level talismans"):
            unaccounted_for_talismans = [data.talisman for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA]
            for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
                # For included levels, test that unique talismans are placed
                if data.level != self.level_to_exclude:
                    test_loc = self.world.get_location(data.talisman_location)
                    self.assertIn(test_loc.item.name, unaccounted_for_talismans, f"More than one {test_loc.item.name} found.")
                    self.assertFalse(self.count(test_loc.item.name))
                    unaccounted_for_talismans.remove(test_loc.item.name)

            # If level 2-6 is excluded, check that the excluded talisman is collected
            if self.level_to_exclude > 1:
                self.assertEqual(len(unaccounted_for_talismans), 1)
                self.assertTrue(self.count(unaccounted_for_talismans[0]))
            else:
                self.assertEqual(len(unaccounted_for_talismans), 0)

class TestInPool(Turok2TalismanAndFeatherTestBase):
    """ Tests RandomizeTalismans.option_in_pool """
    options = {
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_in_pool
    }

    def test_talisman_in_pool(self) -> None:
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            self.assert_item_in_pool(data.talisman)

class TestRandomizeEagleFeathersOn(Turok2TalismanAndFeatherTestBase):
    """ Tests when feathers are randomized. """
    options = {
        "excluded_levels": [],
        "randomize_eagle_feathers": True
    }

    def test_randomize_eagle_feathers_in_item_pool(self) -> None:
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            self.assert_item_in_pool(data.feather)

    def test_randomize_eagle_feathers_required_for_talisman_locations(self) -> None:
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            self.assertAccessDependency([data.talisman_location], [[data.feather]])

class TestRandomizeEagleFeathersOff(Turok2TalismanAndFeatherTestBase):
    """ Tests when feathers are not randomized. """
    options = {
        "excluded_levels": [],
        "randomize_eagle_feathers": False
    }

    def test_randomize_eagle_feathers_in_vanilla_locations(self) -> None:
        for data in self.TALISMAN_AND_FEATHER_LOCATION_DATA:
            self.assert_location_has_item(data.feather_location, data.feather)
