import tempfile
import unittest
import zipfile
from pathlib import Path
import pack
class PackTests(unittest.TestCase):
    def test_all(self):
        self.assertEqual(len(list(pack.ROOT.iterdir())),6)
        for p in pack.ROOT.iterdir(): self.assertTrue(pack.validate(p))
    def test_individual(self):
        with tempfile.TemporaryDirectory() as d:
            f=pack.pack(pack.ROOT/'repo-launcher',Path(d)/'skill.zip')
            with zipfile.ZipFile(f) as z:
                self.assertIn('repo-launcher/SKILL.md',z.namelist());self.assertIn('repo-launcher/scripts/launch.py',z.namelist());self.assertTrue(all(n.startswith('repo-launcher/') for n in z.namelist()));self.assertIsNone(z.testzip())
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'skill.zip'; f.write_text('keep')
            with self.assertRaises(FileExistsError): pack.pack(pack.ROOT/'evidence-audit',f)
            self.assertEqual(f.read_text(),'keep')
    def test_invalid_name(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad';p.mkdir();(p/'SKILL.md').write_text('---\nname: different\ndescription: Test\n---\ntext')
            with self.assertRaises(ValueError): pack.validate(p)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'valid';p.mkdir();(p/'SKILL.md').write_text('---\nname: valid\ndescription: Test\n---\ntext');(p/'unsafe').symlink_to('/tmp')
            with self.assertRaises(ValueError):pack.validate(p)
    def test_inside(self):
        p=pack.ROOT/'evidence-audit'
        with self.assertRaises(ValueError): pack.pack(p,p/'skill.zip')
