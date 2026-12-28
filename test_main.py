"""Tests for the game-intro profile validation.

Run with: python3 -m unittest -v
"""

import unittest

from main import build_profile, main, normalize_level, validate_age, validate_name


class ValidationTests(unittest.TestCase):
    def test_valid_profile(self):
        profile = build_profile("  Ahmed   Farag ", "21", "Advanced")
        self.assertEqual(profile.name, "Ahmed Farag")
        self.assertEqual(profile.age, 21)
        self.assertEqual(profile.level, "advanced")
        self.assertEqual(profile.suggested_difficulty, "Hard")
        self.assertIn("Your information has been confirmed.", profile.card())

    def test_age_validation(self):
        self.assertEqual(validate_age(" 30 "), 30)
        for bad in ["", "abc", "21.5", "0", "-3", "121"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    validate_age(bad)

    def test_name_validation(self):
        self.assertEqual(validate_name("  Sara  "), "Sara")
        with self.assertRaises(ValueError):
            validate_name("   ")
        with self.assertRaises(ValueError):
            validate_name("x" * 61)

    def test_level_validation(self):
        self.assertEqual(normalize_level(" BEGINNER "), "beginner")
        with self.assertRaises(ValueError):
            normalize_level("pro")

    def test_each_level_maps_to_a_difficulty(self):
        expected = {
            "beginner": "Easy",
            "intermediate": "Normal",
            "advanced": "Hard",
            "expert": "Nightmare",
        }
        for level, difficulty in expected.items():
            self.assertEqual(
                build_profile("Test", 25, level).suggested_difficulty, difficulty
            )

    def test_cli_flags(self):
        self.assertEqual(main(["--name", "Ahmed", "--age", "21", "--level", "expert"]), 0)
        self.assertEqual(main(["--name", "Ahmed", "--age", "old", "--level", "expert"]), 2)


if __name__ == "__main__":
    unittest.main()
