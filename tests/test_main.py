import csv
import os
import tempfile
import unittest

import main


class TagsToCsvTest(unittest.TestCase):
    def test_pairs_each_article_with_its_title(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out.csv")
            main.tags_to_csv([["bitcoin"], []], ["First title", "Second title"], path)
            with open(path, newline="") as f:
                self.assertEqual(
                    list(csv.reader(f)),
                    [["tag", "head"], ["bitcoin", "First title"], ["", "Second title"]],
                )


if __name__ == "__main__":
    unittest.main()
