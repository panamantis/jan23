import os,sys
import uuid
import re
import collections
import json
import random

import importlib

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)

sys.path.insert(0,LOCAL_PATH+"../")
from VWORLD import A_VWORLD
from VWORLD import VWORLD_ADMIN
from CCM import A_CCM



#0v1#  JC  Mar 20, 2023  Setup

#*NOTE:  This is vworld so ccm contents are accessible via vworld admin


print (" TK IS EATING THE WORLD")

'''
    TK MACHINE

    INGEST UNERS, OUTPUT CCMS for TKOS

    TK:  {} -> CCM -> TKOS
                       ^ whereby once in TKOS space it's self-initiating
'''

## NOTES:

def alg_uner2ccm(uner_dict):
    ## For now almost direct translation
    #- set type.
    CCM=None
    if uner_dict:
        CCM=A_CCM(id=uner_dict['id'],dd=uner_dict)  #id is optional

    return CCM

class THE_TK_MACHINE(A_VWORLD):
    ## This is essentially a dict but want obvious contents
    def __init__(self):
        super(THE_TK_MACHINE,self).__init__(id='tk_machine')
        self.uners={}
        return

    def initialize(self):
        print ("[ ] is TKAPI storage up?")
        return

    def ingest_uner(self,statement):
        ## Define uner format
        #?optional id or as statement
        if not statement: return

        ## Object
        dd={}
        if not isinstance(statement,dict):
            dd['uner']=statement
        else:
            dd=statement

        ## ID
        if not 'id' in dd:
            #dd['id']=str(uuid.uuid4())  #Or statement so retrievable
            dd['id']=statement

        self.uners[dd['id']]=dd

        return
    def get_uner(self,uner_id):
        return self.uners.get(uner_id,None)

    def uner2ccm(self,uner_dict):
        return alg_uner2ccm(uner_dict)

    def store_CCM(self,CCM):
        # storage as TKAPI listener or inate storage module or vworld
        if CCM:
            self.add_ccms([CCM])
        return

    def ccm2tkos(self):
        # which essentially means freedom for self ccm or vworld.ccm
        return


    ## PERSISTENCE
    def store_uner(self):
        #** now vworld so watch where store
        return
    def iter_uners(self):
        # Internal iterator but abstracts to crawling unknown things
        return

    

def run_tkmachine_vworld_eattheworld():
    print ("Some kind of front-end needs to run -- so let it be here")
    print ("No need to go beyond ccm wrapping since that's base computability")

    b=[]
    b+=['ping storage']
    b+=['ping tkos']
    b+=['ping front interfaces']
    b+=["ping system modules (but not really like capex cause thats' another thing"]

    VADMIN=VWORLD_ADMIN()  #Ideally separate but keep loosely coupled for now

    ## UNER STATEMENTS

    uner_samples=[]
    uner_samples+=['capability statement sample']
    uner_samples+=['unindexed business']
    uner_samples+=['google business']
    uner_samples+=['jons past code']

    TK_MACHINE=THE_TK_MACHINE()

    for uner_statement in uner_samples:
        TK_MACHINE.ingest_uner(uner_statement)

    ## UNER TO CCM
    for uner_id in TK_MACHINE.uners:
        uner_dict=TK_MACHINE.get_uner(uner_id)

        if uner_dict:
            CCM=TK_MACHINE.uner2ccm(uner_dict)

            ## CCM TO STORAGE
            if CCM:
                print ("[ok store ccm] "+str(CCM))
                TK_MACHINE.store_CCM(CCM)


    ## Auto retreival for processing further?

    ## SAVE/UPDATE VWORLD
    #- though, won't save tk uners since not a vworld specifically
    VADMIN.save_VWORLD(TK_MACHINE)

    return


if __name__=='__main__':
    branches=['run_tkmachine_vworld_eattheworld']
    for b in branches:
        globals()[b]()
        
       



































































