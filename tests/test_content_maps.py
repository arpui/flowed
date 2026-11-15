"""Els tres canals d'una competència han de mirar al mateix id (auditoria A1, 2026-11-15).

L'auditoria va trobar 8 llistes Flash d'A1 amb una `competence` que no existia a
`en-A1.md` (vocab_home, vocab_adjectives, vocab_time…) i un banc d'A2 que havia de
seguir una competència que promocionava a A1. Aquest test fixa:
  1. tota `competence` d'una llista Flash existeix al md del seu nivell;
  2. els fitxers del banc d'un nivell són EXACTAMENT les seves competències;
  3. cap competència nova del 2026-11 neix buida: el servidor en serveix ítems.
"""
import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "hooks"))
import bank as bank_mod  # noqa: E402
import curriculum as cu  # noqa: E402

STEMS = ("en-A1", "en-A2")


class ContentMaps(unittest.TestCase):
    def test_flash_competences_exist_in_the_level_md(self):
        for stem in STEMS:
            cur = cu.load_curriculum(REPO / "curriculum" / f"{stem}.md")
            ids = {c["id"] for c in cur["competencies"]}
            d = REPO / "curriculum" / "flash" / stem
            self.assertTrue(d.is_dir(), stem)
            for f in sorted(d.glob("*.json")):
                cid = json.loads(f.read_text(encoding="utf-8")).get("competence")
                if cid:
                    self.assertIn(cid, ids, f"flash/{stem}/{f.name}: {cid} no és a {stem}.md")

    def test_bank_files_are_exactly_the_level_competences(self):
        for stem in STEMS:
            cur = cu.load_curriculum(REPO / "curriculum" / f"{stem}.md")
            ids = {c["id"] for c in cur["competencies"]}
            files = {f.stem for f in (REPO / "curriculum" / "bank" / stem).glob("*.json")}
            self.assertEqual(files, ids, stem)

    def test_a_bank_item_names_its_own_file(self):
        for stem in STEMS:
            for f in sorted((REPO / "curriculum" / "bank" / stem).glob("*.json")):
                for it in json.loads(f.read_text(encoding="utf-8")):
                    self.assertEqual(it["competence"], f.stem, f"{f.name} {it['id']}")

    def test_the_new_2026_11_competences_have_servable_items(self):
        new = ("a1.prepositions_place", "a1.there_was_were", "a1.comparatives", "a1.vocab_places_town",
               "a1.vocab_home", "a1.vocab_animals", "a1.vocab_verbs", "a1.vocab_time",
               "a1.vocab_places_transport", "a1.vocab_jobs", "a1.vocab_body", "a1.vocab_weather_nature")
        for cid in new:
            self.assertGreaterEqual(len(bank_mod.load_bank(REPO, "en-A1", cid)), 12, cid)

    def test_comparatives_left_a2_and_only_lives_in_a1(self):
        a2 = cu.load_curriculum(REPO / "curriculum" / "en-A2.md")
        self.assertNotIn("a2.comparatives_superlatives", {c["id"] for c in a2["competencies"]})
        self.assertFalse((REPO / "curriculum" / "bank" / "en-A2" / "a2.comparatives_superlatives.json").exists())
        a1 = {c["id"]: c for c in cu.load_curriculum(REPO / "curriculum" / "en-A1.md")["competencies"]}
        self.assertIn("a1.comparatives", a1)
        self.assertFalse(a1["a1.comparatives"]["core"])            # [extra]: no enduria el barem
        ids = {i["id"] for i in bank_mod.load_bank(REPO, "en-A1", "a1.comparatives")}
        self.assertTrue(all(i.startswith("a1.comparatives.") for i in ids))


if __name__ == "__main__":
    unittest.main()
