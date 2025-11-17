import os,sys
import unittest

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from VWORLD import VWORLD_ADMIN


class TestVWORLDS(unittest.TestCase):
    def setUp(self):
        self.VS=VWORLD_ADMIN()


    def test_vworld_iterator(self):
        # does load as well
        count=0
        for vworld_id in self.VS.iter_vworlds():
            print ("> vworld: "+str(vworld_id))
            count+=1
        self.assertGreater(count, 0)


if __name__ == "__main__":
    unittest.main()


