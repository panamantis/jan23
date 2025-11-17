import os,sys
import uuid
import re
import collections
import json
import random
from __builtin__ import True

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v2#  JC  Mar 22, 2023  Setup
#0v1#  JC  Mar  2, 2023  Setup


'''
    TK API
    - single interface for helper/common functions
    - this is part of tk_capability but in own dir for cleaner imports
'''


print ("[ ]  superclass vworld")
print ("[ ]  storage")
print ("[ ]  converge")



class TK_API_SUPPORT(object):
    def __init__(self):
        return
    
    def TODO_generic_storage_indexes(self):
        return



class EASY_TBD_SYSTEM_INTERFACE(object):

    def __init__(self,name=''):
        self.ALGCHAIN=None
        return
    
    def initialize(self):
        self.initialize_algchain()
        return
    
    def dump_capex(self):
        CAPEX=THE_CAPEX()
        return THE_CAPEX()
    
    def initialize_algchain(self):
        ## Live in system
        if self.ALGCHAIN is None:
            self.ALGCHAIN=THE_ALGCHAIN()
        return

    

def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































