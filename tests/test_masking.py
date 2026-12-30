import re, unittest
from instinctbench.masking import mask_item, nameless
class Masking(unittest.TestCase):
    def test_people_go_and_numbers_stay(self):
        t = "Special Agent in Charge John Murphy said Maria de la Cruz Lopez, 41, and Ilie Stoian were charged with 3 counts. Murphy thanked the 12 officers."
        r = nameless(t)[0]
        for n in ("Murphy", "Maria", "Lopez", "Stoian"): self.assertNotIn(n, r)
        self.assertEqual(re.findall(r"\d+", t), re.findall(r"\d+", r)); self.assertEqual(r.count("[person A]"), 2)
    def test_offices_firms_and_places_stay(self):
        t = "The Federal Reserve Bank of New York and Wells Fargo paid $3 million in Baton Rouge on April 5, 2021, under the False Claims Act."
        self.assertEqual(nameless(t)[0], t)
    def test_the_evidence_is_masked_with_the_text(self):
        s, e = mask_item("April Carson, 35, of Houston, pleaded guilty.", '{"sentence": "April Carson pleaded guilty to 2 counts.", "n": 2}')
        self.assertNotIn("Carson", s + e); self.assertIn('"n": 2', e)
    def test_a_long_list_of_people_adds_no_digits(self):
        first = "James Robert William David Richard Thomas Charles Daniel Matthew Anthony Steven Paul Andrew Kenneth Joshua Kevin Brian George Edward Ronald Timothy Jason Jeffrey Ryan Jacob Gary Nicholas Eric Jonathan Stephen".split()
        last = "Smith Johnson Williams Garcia Miller Davis Rodriguez Martinez Hernandez Lopez Gonzalez Wilson Anderson Moore Jackson Martin Thompson Harris Sanchez Clark Ramirez Lewis Robinson Walker Allen Wright Scott Torres Nguyen Flores".split()
        r = nameless("Charged were " + ", ".join("%s %s, %d" % (a, b, 30 + i) for i, (a, b) in enumerate(zip(first, last))) + ".")[0]
        self.assertEqual(re.findall(r"\d+", r), [str(30 + i) for i in range(30)]); self.assertIn("[person AA]", r)
if __name__ == "__main__": unittest.main()
