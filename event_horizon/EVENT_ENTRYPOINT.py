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
from event_horizon import Event_Horizon
from e_algchain import THE_ALGCHAIN
from e_capex import THE_CAPEX


#0v1#  JC  May 19, 2023  Setup

'''
'''


def event_horizon_notes():

    print ("Notes from event horizon:")
    nn=[]
    nn+=['slim waitress']

    nn+=['capability statements','yes add','yes agency pull','suggest']
    nn+=['exists always','suggests']

    nn+=['action']
    nn+=['TKAPI']
    nn+=['TKOS.capex','TKOS.capex.ccm']
    nn+=['TKOS.capex.algchain']

    print ("EVENT_HORIZON is a CCM so implements alg stack layers")

    print ("BIG DEAL?  Obvious:  CCM alg/obj")

    return

def process_ccm(CCM,Algchain):
    meta={}


    #####################################################################
    ### FIND THE NEED  (DEMAND)
    #
    CAPEX=THE_CAPEX()   #HELPER + manage algchain

    ## CCM.ALGS
    for alg_name in CCM.iter_algs(): pass

    ## CCM.NEEDS
    for need_name in CCM.iter_needs():
        Algchain.needs_add(need_name=need_name)

    ## DEFAULT NEEDS?
    Algchain.needs_add(need_name='cycle_exhaust')
    #####################################################################


    #####################################################################
    ### FILL THE NEED  (SUPPLY)
    #
    #- hard code call
    #- 
    print ("[TKOS] need<>offer handshake")

    ### NEED SPECIFIC BRANCH::
    #> Event Horizon NEEDS to run the exaust universal listener!
    results={}  ## Per need
    if Algchain.is_need('layer1_universal_listener'):
        print ("TKOS")
        print ("1. find alg that matches need")
        print ("2. run alg")
        print ("3. add alg results to algchain pool")

        # If method name 'layer1_universal_listener' exists in CCM

        ### ALG (or ccm) offering specific branch::
        ## OPTION 1:  check if CCM has capability/offer/alg
        ## OPTION 2:  hasattr:
        results={}
        if hasattr(CCM,'layer1_universal_listener'):
            exhausts=Algchain.filter_pool(kind='exhaust',remove=True)
            results=CCM.layer1_universal_listener(givens=exhausts)
            Algchain.needs_remove(need_name='layer1_universal_listener')

    ### NEED SPECIFIC BRANCH::
    results={}
    if Algchain.is_need('cycle_exhaust'):
        ## Hard code alg 'solution'
        local_exhausts=CCM.alg1_exhaust()
        Algchain.pool_add(dict={},items=local_exhausts,the_type='exhaust')

    #
    #####################################################################

    return [],meta



def event_horizon_entrypoint():

    CCM=E_CCM()
    EH=Event_Horizon()

    AC=THE_ALGCHAIN()

    ## SAMPLE SUPPLIER PRE-REGISTRATION
    CCM_B=E_CCM()
    AC.register_CCM(CCM_B)

    counter=0
    while True:
        counter+=1

        print ("Size of algchain pool: "+str(len(AC.pool)))

        ## CCM SPECIFICS
        items,meta=process_ccm(CCM,AC)

    
        ## EVENT HORIZON SPECIFICS
        items,meta=process_ccm(EH,AC)

        if counter>3:
           break


    AC.shutdown()
    return




if __name__=='__main__':
    branches=['ccm2ccm_distributed_execution']
    branches=['event_horizon_entrypoint']

    for b in branches:
        globals()[b]()
        
       



































































