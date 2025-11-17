import os,sys
import uuid
import copy
import re
import time
import collections
import json
import random

from CCM import A_CCM

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

## **storeall.py for db integration
from ystorage.ystorage_handler import Storage_Helper
#from db_interface_plus import Database_Base

#0v1#  JC  Apr 25, 2023  Setup

'''
    RUN TK FOREVER SERVICE
'''
    
def run_tk(cycles=0):
    cycle_pause=3
    last_note=''
    note=''
    c=0
    while True:
        c+=1
        #print ("*this TK service should always be running.")

        print ("THESEA RE TK_VWORLD.echos -> caps -> needs -> algchain or dev")

        ## JONS' RANDOM STATEMENTS ABOUT TK
        recall=[]
        recall+=['capability statement users as start of cap definitions']
        recall+=['uners before ccms']
        recall+=['plinka is std entry AND paths.']
        recall+=['ai_docs.put meta with document']
        recall+=['usenet.categorical.descriptions']

        recall+=['better tk forever service running then nothing listening']
        recall+=['recall line-in-sand: regular world']
        recall+=['recall line-in-sand: get to vworld']
        recall+=['recall line-in-sand: STREAMS or collections of projects or vworlds']
        recall+=['recall line-in-sand: get to ccms + algs']
        recall+=['recall line-in-sand: ask algchain via capex']

        recall+=['@vworld you get template for onboarding problem/system']

        #Apr 26, 2023
        recall+=['endless entrypoints and paths with plinka']
        recall+=['simplest is 1 alg 1 ccm']
        recall+=['<list vworlds>[ ]']
        recall+=['LINES IN SAND!!! help with top usenet addresses']
        recall+=['vworld index/addresses/uri/urls for virtual space (recall, 3-words has NFT)']

        recall+=['TruthKit index of computable space']
        recall+=['TKidx: Vworlds.list']
        recall+=['TKidx: Regular_world.list']
        recall+=['TKidx: Codebases.list']
        recall+=['TKidx: Uners.list']
        recall+=['TKidx: Stream.campaigns.list']
        recall+=['TKidx: Stream.project.list']
        recall+=['TKidx: Algs.list']
        recall+=['TKidx: (needs|offers).list']
        recall+=['TKidx: PITCH.problem.list']
        recall+=['TKidx: CCMS.list']
        recall+=['TKidx: Vworld1.algs.list']
        recall+=['TKidx: Computability.state_metric']
        recall+=['TKidx: Algchain.AI.list']
        recall+=['TKidx: Algchain.helpers.list']
        recall+=['TKidx: CapMrkt.pool.list (holding)']
        recall+=['TKidx: TK.API.list']
        recall+=['TKidx: Capex.cycles.list (activity)']
        recall+=['TKidx: Plinka.entrypoints.list']
        recall+=['TKidx: Plinka.paths.list']
        recall+=['TKidx: tech.list']

        recall+=['List YOUR capabilities (codebase)']
        recall+=['Capabilities exposed via waitress z800?']

        ## Capabilities
        caps=[]
        caps+=['ccm has capability abc']
        caps+=['capability on local machine']
        caps+=['capability on remote machine']
        caps+=['capability on algchain']
        caps+=['capability as scoped']
        caps+=['capability as abstract']
        caps+=['capability finding machine']



        while note==last_note:
            note=random.choice(recall)
        last_note=note

        print ("TK> "+note)

        if not cycles:
            time.sleep(cycle_pause)
        elif c>=cycles:
            break
    return



if __name__=='__main__':
    branches=['run_tk']
    for b in branches:
        globals()[b]()
        
       



































































