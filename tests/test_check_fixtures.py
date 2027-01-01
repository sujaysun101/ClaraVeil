import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from check_fixtures import check_fixtures
class T(unittest.TestCase):
    def _dir(self,files):
        tmp=tempfile.mkdtemp()
        for n,c in files.items(): Path(tmp,n).write_text(c)
        return tmp
    def test_valid(self): self.assertEqual(check_fixtures(self._dir({"a.json":'{"x": 1}'})),[])
    def test_bad(self): self.assertEqual(len(check_fixtures(self._dir({"a.json":"{nope","b.json":"{}"}))),2)
if __name__=="__main__": unittest.main()
