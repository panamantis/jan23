import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)

from VWORLD import A_VWORLD
from CCM import A_CCM
from CAPEX import THE_CAPEX

sys.path.insert(0,LOCAL_PATH+"../")



#0v1#  JC  Mar 19, 2023  Put here for now


'''
    Endpoints + infrastructure
    - hello ehub?
'''


def dev1():
    print ("/mods/mod_truthkit/ehub.py")

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































