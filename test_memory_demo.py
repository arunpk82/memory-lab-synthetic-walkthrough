import unittest

from memory_demo import walk


class MemoryWalkthroughTests(unittest.TestCase):
    def test_only_source_verification_and_decision_change(self):
        self.assertEqual(walk(True)[:3], walk(False)[:3])

    def test_current_verified_note_allows_answer(self):
        self.assertIn("Answer: Cabinet B", walk(True)[-1])

    def test_unverified_note_does_not_reuse_historical_answer(self):
        result = walk(False)[-1]
        self.assertIn("Defer", result)
        self.assertNotIn("Answer:", result)
        self.assertIn("Check the inventory", result)


if __name__ == "__main__":
    unittest.main()
