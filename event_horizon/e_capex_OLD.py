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
from eccm import E_CCM

#0v1#  JC  May 19, 2023  Setup
print ("*MOVED TO TKS")

'''
    EVENT HORIZON
    - is a CCM
    - is the 'Helper'
    - activity listener
    *see event_entrypoint for details.

'''

class THE_CAPEX(E_CCM):
    ## Manages algchain

    def __init__(self, name='', id='',dd={},*args, **kwargs):
        super(THE_CAPEX,self).__init__(name=name,id=id,dd=dd)
        return

    def TODO_profile_ccm_capability(self):
        return
    def TODO_TKOS_cycle(self):
        return
    def TODO_help_algchain(self):
        return


def lets_recall_standard_algstack_layers():
    layers=[]
    layers+=['layer1_universal_listener']
    layers+=['layer2_universal_responder']
    layers+=['layer3_universal_broadcast']
    layers+=['layer4_universal_log']
    layers+=['layer5_universal_crud']

    need_tree=[]
    need_tree+=['the_need_tree']
    need_tree+=['past needs']
    need_tree+=['current needs']
    need_tree+=['future needs']

    return

def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































