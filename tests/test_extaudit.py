import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from extaudit import analyze
class T(unittest.TestCase):
 def test_risky(self):self.assertGreaterEqual(analyze({'name':'X','permissions':['cookies','<all_urls>','debugger']})['score'],60)
 def test_safe(self):self.assertLess(analyze({'name':'X','permissions':['storage']})['score'],25)
if __name__=='__main__':unittest.main()
