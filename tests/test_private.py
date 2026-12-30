"""The check for private people's names in items."""
import unittest
from instinctbench.private import named
class Private(unittest.TestCase):
    def test_names_of_people_are_found(self):
        for t in ("TUITION PAYMENT FOR MARK STEVENSON.", "The invoice went to Mary T. O'Neill on Friday", "Contact Robert Wood for details", "Permission sought by Stephen Murphy", "JOHN MURPHY FELL FROM A LADDER", "It was David Young who called", "Inspector David Hall called"): self.assertTrue(named(t), t)
    def test_places_firms_and_words_are_not(self):
        for t in ("BUILDING SUPPLY AT JAMES STREET", "John Smith Road works", "William Cobbett Junior School", "Virginia Beach, Santa Rosa and Baton Rouge", "The mark will be given by the park", "JOHN DEERE TRACTOR PARTS", "Wells Fargo Bank paid Morgan Stanley", "A flight to Hong Kong", "Joseph Hall Library", "Mark all boxes"): self.assertFalse(named(t), t)
