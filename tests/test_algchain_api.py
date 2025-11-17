import os,sys
import unittest

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from VWORLD import VWORLD_ADMIN
from algchain.algchain_api import ALGCHAIN_API_HELPER


class TestVWORLDS(unittest.TestCase):
    def setUp(self):
        self.AA=ALGCHAIN_API_HELPER()


    def test_algchain_helper(self):
        self.assertTrue(self.AA.ping())

if __name__ == "__main__":
    unittest.main()


