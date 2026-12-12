import unittest,tempfile,shutil,json,subprocess,sys
from pathlib import Path
from atlas import ROOT,install,verify,search
class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.base=Path(self.tmp.name);self.root=self.base/'repo';self.name='atlas-focus-steps'
        (self.root/'skills').mkdir(parents=True);self.pkg=self.root/'skills'/self.name
        shutil.copytree(ROOT/'skills'/self.name,self.pkg)
        (self.root/'catalog.json').write_text(json.dumps({'packages':[{'name':self.name,'path':'skills/'+self.name}]}))
    def tearDown(self):self.tmp.cleanup()
    def test_installs_verified_content(self):
        target=install(self.name,self.base/'dest',self.root);self.assertEqual(verify(target)['name'],self.name)
    def test_refuses_overwrite(self):
        target=install(self.name,self.base/'dest',self.root);(target/'sentinel').write_text('keep')
        with self.assertRaises(ValueError):install(self.name,self.base/'dest',self.root)
        self.assertEqual((target/'sentinel').read_text(),'keep')
    def test_rejects_tampering_before_destination_created(self):
        (self.pkg/'SKILL.md').write_text('tampered')
        with self.assertRaises(ValueError):install(self.name,self.base/'dest',self.root)
        self.assertFalse((self.base/'dest').exists())
    def test_rejects_manifest_traversal(self):
        p=self.pkg/'package.json';d=json.loads(p.read_text());d['files']['../outside']='0'*64;p.write_text(json.dumps(d))
        with self.assertRaises(ValueError):verify(self.pkg)
    def test_rejects_unmanifested_file(self):
        (self.pkg/'extra.txt').write_text('unexpected')
        with self.assertRaises(ValueError):verify(self.pkg)
    def test_rejects_symlink(self):
        (self.pkg/'leak').symlink_to(self.base/'private')
        with self.assertRaises(ValueError):verify(self.pkg)
    def test_rejects_invalid_name(self):
        with self.assertRaises(ValueError):install('../bad',self.base/'dest',self.root)
    def test_hebrew_search_returns_relevant_candidate(self):
        names=[p['name'] for p in search('אקסל נוסחאות')];self.assertIn('atlas-spreadsheet-workbench',names)
class BuildTests(unittest.TestCase):
    def test_rebuild_is_reproducible(self):
        before=(ROOT/'dist/SHA256SUMS').read_bytes()
        subprocess.run([sys.executable,str(ROOT/'tools/build.py')],check=True,capture_output=True)
        self.assertEqual((ROOT/'dist/SHA256SUMS').read_bytes(),before)
        for folder in (ROOT/'skills').iterdir():verify(folder)
if __name__=='__main__':unittest.main()
