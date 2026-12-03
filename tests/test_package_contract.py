# SPDX-License-Identifier: Apache-2.0
import hashlib
import json
import pathlib
import zipfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
REFERENCE_FILES = (
    "reference/__init__.py",
    "reference/gate.py",
    "reference/commission.py",
    "reference/deliberation.py",
)
COMMISSION_DOC = "docs/ADAPTIVE_FUNCTIONAL_COMMISSIONS.md"
MIGRATION_DOC = "docs/MIGRATION_AND_COMPATIBILITY.md"


class PackageContractTests(unittest.TestCase):
    def test_method_archive_contains_exact_reference_api_and_contract(self):
        archive = ROOT / "releases" / "prisma-method.zip"
        with zipfile.ZipFile(archive) as z:
            names = set(z.namelist())
            self.assertIn(COMMISSION_DOC, names)
            self.assertIn(MIGRATION_DOC, names)
            manifest = json.loads(z.read("MANIFEST.json"))
            self.assertEqual(manifest["version"], "0.3.0-rc.1")
            for path in REFERENCE_FILES:
                self.assertIn(path, names)
                content = z.read(path)
                self.assertEqual(content, (ROOT / path).read_bytes())
                self.assertEqual(manifest["files"][path], hashlib.sha256(content).hexdigest())
            migration = z.read(MIGRATION_DOC)
            self.assertEqual(migration, (ROOT / MIGRATION_DOC).read_bytes())
            self.assertEqual(manifest["files"][MIGRATION_DOC], hashlib.sha256(migration).hexdigest())

    def test_skill_archive_bundles_exact_reference_api_and_contract(self):
        archive = ROOT / "releases" / "prisma-skill.zip"
        with zipfile.ZipFile(archive) as z:
            names = set(z.namelist())
            self.assertIn("prisma/SKILL.md", names)
            self.assertEqual(z.read("prisma/SKILL.md"), (ROOT / "skills/prisma/SKILL.md").read_bytes())
            self.assertIn("prisma/references/" + COMMISSION_DOC, names)
            self.assertIn("prisma/references/" + MIGRATION_DOC, names)
            manifest = json.loads(z.read("prisma/references/MANIFEST.json"))
            self.assertEqual(manifest["version"], "0.3.0-rc.1")
            for path in REFERENCE_FILES:
                bundled_path = "prisma/references/" + path
                self.assertIn(bundled_path, names)
                content = z.read(bundled_path)
                self.assertEqual(content, (ROOT / path).read_bytes())
                self.assertEqual(manifest["files"][path], hashlib.sha256(content).hexdigest())
            migration = z.read("prisma/references/" + MIGRATION_DOC)
            self.assertEqual(migration, (ROOT / MIGRATION_DOC).read_bytes())
            self.assertEqual(manifest["files"][MIGRATION_DOC], hashlib.sha256(migration).hexdigest())

    def test_checksum_manifest_matches_both_archives(self):
        sums = ROOT / "releases" / "SHA256SUMS"
        expected = {}
        for line in sums.read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            expected[name.strip()] = digest
        for name in ("prisma-method.zip", "prisma-skill.zip"):
            digest = hashlib.sha256((ROOT / "releases" / name).read_bytes()).hexdigest()
            self.assertEqual(expected[name], digest)


if __name__ == "__main__":
    unittest.main()
