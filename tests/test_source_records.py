import json
import unittest
from datetime import datetime
from pathlib import Path


class SourceRecordsTest(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "data" / "source_records.json"
        self.data = json.loads(path.read_text(encoding="utf-8"))

    def instant(self, value):
        instant = datetime.fromisoformat(value)
        self.assertIsNotNone(instant.utcoffset())
        return instant

    def test_source_documents_agree(self):
        base = self.data["licenses"][0]
        proposal, carveout = self.data["proposals"]
        self.assertLess(set(base["markets"]), set(proposal["markets"]))
        self.assertIn(carveout["customer"], base["except_customers"])
        a, b, c = self.data["sales"]
        self.assertEqual(a["trade_ref"], b["trade_ref"])
        self.assertNotEqual(a["report_ref"], b["report_ref"])
        self.assertLess(a["sold_on"], self.data["royalties"][1]["to"])
        self.assertGreater(c["sold_on"], self.data["royalties"][1]["to"])

