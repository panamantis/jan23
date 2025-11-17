import os,sys
import uuid
import re
import collections
import json
import random
import uuid

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from CCM import A_CCM
from event_horizon.eccm import E_CCM

#0v1#  JC  Jun 10, 2023  Setup

'''
    SAURON
    - a top entrypoint
    -
'''

class SAURON():
    def __init__(self):
        return

    def start(self):
        return

    def list_all_capability(self):
        ## BIG CONVERGENCE
        caps=[]
        caps+=['[path:SAURON]']      # design theory
        caps+=['SLA_Autospawn']
        caps+=['sauron something']
        caps+=['ccm object']
        caps+=['ccm self hosting object']

        return

    def where_is_ccm(self):
        return A_CCM()

    def where_is_eccm(self):
        return E_CCM()


def dev1():

    SS=SAURON()

    print ("WHERE ARE THE CAPABILITY UNITS -- that's it")

    CCM=SS.where_is_ccm()

    ECCM=SS.where_is_eccm()


    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































