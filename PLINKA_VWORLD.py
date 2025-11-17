import os,sys
import uuid
import re
import collections
import json
import random

import importlib

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)

from VWORLD import A_VWORLD
#from system_interface import SYSTEM_INTERFACE
from CCM import A_CCM

sys.path.insert(0,LOCAL_PATH+"../")



#0v2#  JC  Mar 23, 2023  Setup
#0v1#  JC  Mar  1, 2023  Setup

'''
    PLINKA
    - ENTRYPOINTS!
    - ENTRYPOINTS!
    - ENTRYPOINTS!
'''

## NOTES:

class Plinka_VWORLD(A_VWORLD):
    def __init__(self):
        self.name='plinka'
        super(Plinka_VWORLD, self).__init__(name=self.name)
        return
    
    def list_plinka_capabilities(self):
        caps=[]
        caps+=['think in terms of paths']
        caps+=['boot system']
        caps+=['launch entrypoint']
        #caps+=['']
        return caps

    def embrace_pathways(self):
        return


def vworld_plinka_pipeline(config={}):
    b=[]
    b+=['init_core_modules']
    
    PLINKA=Plinka_VWORLD()

    print ("> see plinka_paths/entry_plinka_paths...")
    print ("[info] plinko vworld has capability: "+str(PLINKA.list_plinka_capabilities()))

    TOP_PATHS=['plinka','tkos','vworld','tkcap']
    TOP_PATHS+=['plinka.test.tkos']

    while True:
        print ("> check config")
        print ("> core entrypoints")
        print ("> core modules init")
        break
    
    print ("[info] done plinka pipeline")
    return

def get_config():
    return {}

def call_plinka_pipeline():
    config=get_config()
    vworld_plinka_pipeline(config=config)
    return


if __name__=='__main__':
    branches=['call_plinka_pipeline']
    for b in branches:
        globals()[b]()
        
       



































































