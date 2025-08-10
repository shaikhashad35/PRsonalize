import unittest
from modules.rephraser import Rephraser

class TestRephraser(unittest.TestCase):
    def setUp(self):
        self.rephraser = Rephraser()

    def test_rephrase(self):
        base_message = "We are excited to collaborate with you on this campaign."
        influencer_name = "Alex"
        influencer_description = "tech reviews and gadget unboxings"
        expected_output = (
            "Hi Alex, we love your work in tech reviews and gadget unboxings! "
            "We think our message aligns perfectly with your audience. We are excited to collaborate with you on this campaign."
        )
        result = self.rephraser.rephrase(base_message, influencer_name, influencer_description)
        self.assertEqual(result, expected_output)

if __name__ == "__main__":
    unittest.main()