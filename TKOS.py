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

sys.path.insert(0,LOCAL_PATH+"../")



#0v1#  JC  Mar 20, 2023  Setup

'''
    OBSERVATION ONLY!
    OBSERVATION ONLY!
    OBSERVATION ONLY!
    OBSERVATION ONLY!
    TKOS space

    ** see TKOS_VWORLD_ALGS for algs to support tkos space
'''

## NOTES:


class SPACE_UNIT(object):
    # "like ram but for ccms"
    ## This is essentially a dict but want obvious contents
    def __init__(self,id=None):
        self.id=id or str(uuid.uuid4())
        self.active_need={}
        self.results={}
        return
    def __eq__(self, __o: object) -> bool:
        return self.id==__o.id

    def note_active_need(self,need_dict):
        # Essentially a ccm
        self.active_need=need_dict
        return

    def note_results(self,results):
        self.results=res
        return

#    def set_dict(self,dd):
#        # Essentially a ccm
#        return
#    def set_ccm(self,ccm):
#        return
#    def set_alg(self,alg):
#        return
#    def set_exe_results(self,exe_results):
#        return


class TKOS_SPACE(A_VWORLD):
    def __init__(self):
        super(TKOS_SPACE,self).__init__(id='tkos_space',dd={})
        return

    def iter_ccms(self):
        return super().iter_ccms()

    def query_space(self,query):
        queries=[]
        return
    

def tkos_happenings():
    print ("SEE:  TKOS_VWORLD_ALGS")

    print ("TKOS has vworld with collection of algs")

    print ("The TKOS space just recognizes/visibility into the CCMs and their needs")

    SPACE={}

    while True:
        SPACE['count']=SPACE.get('count',0)+1
        if not 'SUNIT' in locals(): SUNIT=SPACE_UNIT()

        ## SPACE ACTIVITIES  (see queries)

        print ("SUNIT EXISTS ON EVERY PASS")
        print ("- recall, plinka can enter anyhow")
        print ("- TKOS space does NOT inititate actvitiy")
        print ("- but, in tracking, it centralizes activity flows (seems subtle but ok)")

        b=[]
        b+=['plinka attention to any entrypoint']
        b+=['sunits exist']

        ## CORE OBJECTS
        b+=['ccms exist']
        b+=['capex exists']
        b+=['algchain exists']
        b+=['exe sandbox exists']

        ## CORE 2
        b+=['vworlds.vworld.ccm']
        b+=['capability statements'] #usenet + ux

        ### FOCUS ON S UNITS + LOCALS:
        c=[]
        c+=['list ccm dicts']
        c+=['list ccm dicts without needs']
        c+=['list ccm dicts with needs']

        c+=['count capex profiles done']
        c+=['count requests to algchain']
        c+=['count executions']

        break

    return


def tkos_queries():
    print ("Of course, observational only -- but queries works")
    #** for now keep in TKOS_VWORLD_ALGS and keep this lean

    return

def dev1():
    TKSPACE=TKOS_SPACE()
    return

if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































