from .bases import Turok2TestBase, Turok2TalismanTestBase
from ..options import RandomizeTalismans
from test.param import classvar_matrix

@classvar_matrix(level_to_exclude = range(0, 6))
class TestVanillaInPoolIfLevelExcludedTalismans(Turok2TalismanTestBase):
    """ Tests RandomizeTalismans.option_vanilla_in_pool_if_level_excluded """
    run_default_tests = False
    options = {
        "starting_levels": ["Random"],
        "randomize_talismans": RandomizeTalismans.option_vanilla_in_pool_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.options["excluded_levels"] = cls.get_excluded_levels()

    def test_talisman_vanilla_in_pool_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman should be in its vanilla location"):
            self.assert_talisman_is_vanilla(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)

@classvar_matrix(level_to_exclude = range(0, 6))
class TestVanillaStartWithIfLevelExcludedTalismans(Turok2TalismanTestBase):
    """ Tests RandomizeTalismans.option_vanilla_in_pool_if_level_excluded """
    run_default_tests = False
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_vanilla_start_with_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.options["excluded_levels"] = cls.get_excluded_levels()

    def test_talisman_vanilla_start_with_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman should be in its vanilla location"):
            self.assert_talisman_is_vanilla(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)
        with self.subTest("Should start with excluded level talismans"):
            for talisman_location, talisman_data in self.TALISMAN_LOCATION_DATA.items():
                if talisman_data.level == self.level_to_exclude:
                    self.assertTrue(self.count(talisman_data.vanilla_item))
                else:
                    self.assertFalse(self.count(talisman_data.vanilla_item))

@classvar_matrix(level_to_exclude = range(0, 6))
class TestShuffleInPoolIfLevelExcludedTalismans(Turok2TalismanTestBase):
    """ Tests RandomizeTalismans.option_shuffle_in_pool_if_level_excluded """
    run_default_tests = False
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_shuffle_in_pool_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.options["excluded_levels"] = cls.get_excluded_levels()

    def test_talisman_shuffle_in_pool_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman location should contain a talisman"):
            self.assert_talisman_is_shuffled(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)

@classvar_matrix(level_to_exclude = range(0, 6))
class TestShuffleStartWithIfLevelExcludedTalismans(Turok2TalismanTestBase):
    """ Tests RandomizeTalismans.option_shuffle_start_with_if_level_excluded """
    run_default_tests = False
    options = {
        "starting_levels": ["Random"],
        "excluded_levels": [],
        "randomize_talismans": RandomizeTalismans.option_shuffle_start_with_if_level_excluded,
        "randomize_eagle_feathers": True
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.options["excluded_levels"] = cls.get_excluded_levels()

    def test_talisman_shuffle_start_with_if_level_excluded_talismans(self) -> None:
        with self.subTest("Each talisman location should contain a talisman"):
            self.assert_talisman_is_shuffled(self.level_to_exclude)
        with self.subTest("Each talisman should require its eagle feather"):
            self.assert_talisman_requires_feather(self.level_to_exclude)
        with self.subTest("Should start with excluded level talismans"):
            unaccounted_for_talismans = [talisman.vanilla_item for talisman in self.TALISMAN_LOCATION_DATA.values()]
            for talisman_location, talisman_data in self.TALISMAN_LOCATION_DATA.items():
                # For included levels, test that unique talismans are placed
                if talisman_data.level != self.level_to_exclude:
                    test_loc = self.world.get_location(talisman_location)
                    self.assertIn(test_loc.item.name, unaccounted_for_talismans)
                    self.assertFalse(self.count(test_loc.item.name))
                    unaccounted_for_talismans.remove(test_loc.item.name)

            # If level 2-6 is excluded, check that the excluded talisman is collected
            if self.level_to_exclude > 1:
                self.assertEqual(len(unaccounted_for_talismans), 1)
                self.assertTrue(self.count(unaccounted_for_talismans[0]))
            else:
                self.assertEqual(len(unaccounted_for_talismans), 0)

# Eagle feather tests: On = vanilla locations, Off = they should be in the pool

# @classvar_matrix(level_to_exclude = range(0, 6))
# class TestRandomizeEagleFeathers(Turok2TalismanTestBase):
#     @classmethod
#     def setUpClass(cls) -> None:
#         cls.options["excluded_levels"] = cls.get_excluded_levels()

