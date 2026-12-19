"""Exercise report joins, classification counts, locations and image identity."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("ship_audit", Path(__file__).parents[1] / "ship_audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class ShipAuditTests(unittest.TestCase):
    inventory = (audit.DESIGN / "ship-anatomy.md").read_text()
    report = (audit.DESIGN / "ship-comparison.md").read_text()

    def test_pairing(self):
        pairs = audit.validate(self.inventory, self.report)
        self.assertEqual(len(pairs), 124)
        self.assertEqual(set(audit.images(self.report)), {"S", "L"})

    def test_one_scene_at_a_time(self):
        for prefix, count, other in (("S", 60, "concept-super-cannon.jpg"), ("L", 64, "banner-skybattle.jpg")):
            report = self.report.replace(other, "unavailable")
            rows = audit.validate(self.inventory, report, prefix)
            self.assertEqual([r["id"] for r in rows], [f"{prefix}{n:02d}" for n in range(1, count+1)])
            self.assertEqual(set(audit.images(report, prefix)), {prefix})

    def test_component_operations(self):
        notes = (audit.DESIGN / "ship-operations.md").read_text()
        for prefix in ("S", "L"):
            rows = audit.validate(self.inventory, self.report, prefix)
            audit.add_operations(rows, notes)
            self.assertTrue(all(r["operation"] and r["test"] for r in rows))
            first = f"| {prefix}01 |"
            for bad in (notes.replace(first, "| omitted |"),
                        notes.replace(first, f"| {prefix}02 |"),
                        notes.replace(rows[0]["name"], "Wrong part")):
                with self.assertRaises(ValueError):
                    audit.add_operations(rows, bad)

    def test_sky_materials(self):
        rows = audit.validate(self.inventory, self.report, "S")
        materials = (audit.DESIGN / "ship-materials.md").read_text()
        audit.add_materials(rows, materials)
        self.assertIn("Minecraft gold", rows[43]["material"])
        for bad in (materials.replace("| S44 |", "| S45 |"),
                    materials.replace("| S44 |", "| S61 |"),
                    materials.replace("| Directed |", "| Unknown |")):
            with self.assertRaises(ValueError):
                audit.add_materials(rows, bad)

    def test_siege_materials(self):
        rows = audit.validate(self.inventory, self.report, "L")
        materials = (audit.DESIGN / "ship-materials.md").read_text()
        audit.add_materials(rows, materials)
        self.assertIn("honey", rows[12]["material"])
        with self.assertRaises(ValueError):
            audit.add_materials(rows, materials.replace("| L64 |", "| L65 |"))

    def test_invalid_pairings(self):
        row = next(line for line in self.report.splitlines() if line.startswith("| L01 |"))
        fields = row.split("|")
        for index, value in ((1, "L02"), (2, "Other"), (3, "0,0"), (4, "1344,0"),
                             (5, "Unknown"), (6, ""), (7, "")):
            with self.subTest(field=index), self.assertRaises(ValueError):
                bad = fields.copy()
                bad[index] = value
                audit.validate(self.inventory, self.report.replace(row, "|".join(bad)))
        for bad in ("", row + "\n" + row):
            with self.assertRaises(ValueError):
                audit.validate(self.inventory, self.report.replace(row, bad))

    def test_changed_totals_and_image_record(self):
        with self.assertRaisesRegex(ValueError, "totals"):
            audit.validate(self.inventory, self.report.replace("| Skybattle |", "| Other |"))
        with self.assertRaisesRegex(ValueError, "Reinspect"):
            audit.images(self.report.replace("banner-skybattle.jpg`", "other.jpg`"))
