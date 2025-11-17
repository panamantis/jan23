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



#0v1#  JC  Mar  6, 2023  Setup


'''
    SIMPLEST REALIZED
'''
print ("see simplest realized flowchart ipynb")


def attach_ccm_to_vworld(ccm):
    vworld_id='simplest1'
    VWORLD=A_VWORLD(name=vworld_id)
    return vworld_id,VWORLD

def run_local_alg1(ccm):
    return 'Hello World'

def run_simple1():
    print ("CORE: 1,2,3,4")
    print ("1)  INDEX THINGS")
    print ("2)  VWORLDS     ")
    print ("3)  CAPEX CYCLES")
    print ("4)  UX + BUSINESS")

    print ("GOAL GOAL:   TRADE CAPABILITY")
    print ("> if you can't sustain the simplest then why build the rest?")
    

    TK_API_storage={}
    CAPEX=THE_CAPEX()
    
    while True:

        ## INDEXING: algs, objs, ccms, vworlds
        CCM=A_CCM(name='ccm1')


        ## HELLO VWORLD OR ARE you (CCM) alone?
        if not 'vworld_id' in CCM:
            CCM['vworld_id'],NEW_VWORLD=attach_ccm_to_vworld(CCM)


        CAPEX.ping()
        ###########################
        ## CAPEX LAYER ##
        # [A]  Profile capability
        # [B]  NEED<>OFFER<>EXE transaction

        #      have x?     no?    then run y to get x 
        ##########################################################
        if not 'field1' in CCM: CCM['field1']=run_local_alg1(CCM)
        ##########################################################

        ## ALG WITHIN CAPEX
        CCM=CAPEX.resolve_need(CCM,hint='run_local_capex_alg')

        ## ALG WITHIN ALGCHAIN
        CCM=CAPEX.resolve_need(CCM,hint='run_algchain_alg1')
        
        # or, accept offer and consume|exe it
            
        ## UX
        print ("[info] ccm: "+str(CCM)+" lives in vworld: "+str(CCM['vworld_id']))
        
        break


    return

def run_simple2_TO_VWORLDS():
    print ("Recall core 1,2,3,4")
    print ("VWORLD -> SAAS")
    return

def run_simple3_TO_1234():
    print ("Recall core 1,2,3,4...plinko!")
    print ("1)  INDEX THINGS")
    print ("2)  VWORLDS     ")
    print ("3)  CAPEX CYCLES")
    print ("4)  UX + BUSINESS")

    b=[]
    b+=['Actually do index']
    b+=['Actually do vworlds:  heck, converge ()']
    b+=['capex + algchain are by far the biggest scalable things']

    return

def run_simple4_RECORDS_AUG():
    # if not 'field1' in CCM: CCM['field1']=run_local_alg1(CCM)
    return

def date_driven():

    print ("Heck, why not date driven? Fits with Jons' human rhythm.")

    todays=[]
    todays+=['2023-03-14']

    if '2023-03-14' in todays:
        print ("> vworlds to help organize project development")
    return


if __name__=='__main__':
    branches=['run_simple1']
    branches=['date_driven']
    for b in branches:
        globals()[b]()
        
       



































































