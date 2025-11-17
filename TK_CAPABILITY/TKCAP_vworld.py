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

from VWORLD import A_VWORLD


#0v1#  JC  Mar 22, 2023  Setup


'''
    TK CAPABILITY
    - capability of TK, does not include core CAPEX system (also TKAPI elsewhere)

'''




class TK_CAPABILITY(A_VWORLD):
    def __init__(self):
        return
    

def dev_converge_on_code():
    b=['/jany/*']
    b=['/jany/turing2023*']
    b=['/jany/GOLD']

    return

def dev_converge_on_projects():
    #** put this list into vworld_system since it's a project NOT tk capability
    ps=[]
    return

if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































