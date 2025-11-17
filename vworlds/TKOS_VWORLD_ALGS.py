import os,sys
import uuid
import re
import collections
import json
import random
import copy

import importlib

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)

sys.path.insert(0,LOCAL_PATH+"../")
from VWORLD import A_VWORLD
from VWORLD import VWORLD_ADMIN
from CCM import A_CCM

from TKOS import TKOS_SPACE
from TKOS import SPACE_UNIT

from CAPEX import THE_CAPEX
from algchain.THE_ALGCHAIN import THE_ALGCHAIN
from algchain.EXE_SANDBOX import execute_alg_in_sandbox



#0v1#  JC  Mar 20, 2023  Setup


'''
    TKOS VWORLD ALGS
    - ALG FOCUSED  (vs tkos space objects)
    - keep TKOS observational
    - this is a collection of algs to support TKOS activity
'''


class TKOS_VWORLD(A_VWORLD):
    def __init__(self):
        super(TKOS_VWORLD,self).__init__(id='tkos_algs',dd={})
        return


def dev1():
    print ("ENTER FROM ANYWHERE")
    TKW=TKOS_VWORLD()

    b=[]
    b+=['list assumed tkos core modules']
    b+=['ccm2capex']
    b+=['capex2algchain']
    b+=['algchain2exe']
    b+=['ccm2ui'] # or ccm' prime

    return


def alg_tkos_iter_ccms():
    TSPACE=TKOS_SPACE() #Now with auto init from vspace db
    for CCM in TSPACE.iter_ccms():
        yield CCM
    return

def alg_tkmachine2tkos():
    #> not really a regular alg but good for loading tkos space with SOMETHING
    count=0
    VADMIN=VWORLD_ADMIN()
    TSPACE=TKOS_SPACE() #** load tspace ** auto init now
    TK_MACHINE_VWORLD_NOT_CLASS_JUST_CONTENTS=VADMIN.get_VWORLD('tk_machine')

    for CCM in TK_MACHINE_VWORLD_NOT_CLASS_JUST_CONTENTS.iter_ccms():
        #b=['MOVE_CCM_TO_TKOS']
        b=['COPY_CCM_TO_TKOS']
        if 'COPY_CCM_TO_TKOS' in b:
            if isinstance(CCM,dict):stopp=CCMisdic #dev check
            TSPACE.add_ccms([CCM])
            count+=1
    ## Save update TSPACE
    if count:
        VADMIN.save_VWORLD(TSPACE)
    return count

def alg_iter_tkos_space_ccms():
    ## Auto save on any ccms changed.
    #- saves entire world on any ccm change
    #    ^ bit odd to do it but cleaner for now
    options=['save_at_every_item','save_at_end']

    VADMIN=VWORLD_ADMIN()
    TSPACE=TKOS_SPACE()
    for CCM in TSPACE.iter_ccms():
        ## Filter or check
        org_ccm=copy.deepcopy(CCM.dump()) #not just shallow
        yield CCM
        if not org_ccm==CCM.dump():
            print ("[info] ccm changed -- resaving entire TSPACE vworld: "+str(CCM))

            # save vworld dict
            #- recall recursive save of ccms
            VADMIN.save_VWORLD(TSPACE)  #No need to reload cause iterator is still active

    return

def alg_ccm2profileneed(CCM):
    ## Profile ccm or check need in one step
    CAPEX=THE_CAPEX()

    b=['do_need']
    b+=['do_profile']

    need_dict=CAPEX.profile_need(CCM,hint='')

    if not CCM.name:
        print ("[info] ccm has no name: "+str(CCM))
        need_dict['name']='needs_name'
        CCM.set_need(need_dict)

        print ("NEED NOW: "+str(CCM.needs))

    return need_dict

def alg_algchain_offers(CCM, active_need={}):
    ## CAPEX as helper not a direct path to ALGCHAIN
    # Compile bids/offers
    # active need from spaces

    CAPEX=THE_CAPEX()
    ALGCHAIN=THE_ALGCHAIN()
    CAPEX.touch_algchain(ALGCHAIN)

    ## CAPEX knows what CCM needs are
    #- ultimately map need to offer=alg

    offers=CAPEX.matchmaker_compile_offers(CCM,ALGCHAIN=ALGCHAIN,hint='')

    return offers

def alg_select_best_offer(CCM,offers,active_need={}):
    ## Select best offer step
    offer={}
    if offers:
        offer=random.choice(offers)

    ## Include pointer to active_need
    if not active_need: stopp=expect_active_need
    offer['active_need']=active_need

    return offer

def alg_execute_offer(CCM,offer):
    # active_need is from SPACE UNIT (way to link path)
    # offer -> has 'active_need' cache
    if not 'active_need' in offer: stopp=expect_active_need

    results={}
    print ("[info] @execute offer at ccm: "+str(CCM)+" with need: "+str(offer['active_need'])+" and offer: "+str(offer))

    ## Helpers
    CAPEX=THE_CAPEX()
    ALGCHAIN=THE_ALGCHAIN()
    ALG=None

    ## Review offer
    alg_name=offer.get('alg_name','')

    if alg_name:
        ## Exe
        #* CCM likely updated with output
        results=execute_alg_in_sandbox(alg_name=alg_name,CCM=CCM)

        ASSUME_FULFILLED=True

        if ASSUME_FULFILLED:# and results:
            print ("[debug] assume need fulfilled since got results: "+str(results))

        ## Remove need from CCM
        CCM.remove_need(offer['active_need'])

    ## Save results to CCM (auto resaves if changed)

    return results


def step_through_tkos_usage_v1():
    print (">> keeping it modular")
    print (">> embrace dict as base so can be used in other contexts")

    meta={}
    VADMIN=VWORLD_ADMIN()

    TKW=TKOS_VWORLD()  #** VWORLDS now auto init from db

    ## Load contents of stored vworld into this special class

    b=[]
    b+=['review_tkos_space']
    b+=['capex_profile']
    b+=['algchain']

    ## BASE CCM LEVEL
    #- ccms within tkos space
    for CCM in alg_tkos_iter_ccms():
        meta['count_ccms']=meta.get('count_ccms',0)+1

    ## BASE UNER TO TKOS CHECK
    #- ccms within external tk_machine vworld
    if not meta.get('count_ccms',0):
        #! do via vworld admin!!
        b=['ask_tk_machine']
        if 'ask_tk_machine':# in b:
            count_added=alg_tkmachine2tkos()
            print ("[info] added "+str(count_added)+" ccms from tk_machine")

    #Use spaces as light ram for loosely coupled ccms in pool
    spaces={}
    if 'review_tkos_space' in b:
        ## Recall, space holds the ccms
        for CCM in alg_iter_tkos_space_ccms():
            print ("[info] CCM: "+str(CCM)+" has need: "+str(CCM.need))
            if not CCM.id in spaces:
                SUNIT=SPACE_UNIT(id=CCM.id)
                spaces[SUNIT.id]=SUNIT


    ## Introduct space unit to track individual evolution path
    if not spaces: stopp=expect_spaces

    if 'capex_profile' in b:
        ## Recall, space holds the ccms
        for CCM in alg_iter_tkos_space_ccms():
            ## LOCAL LOGIC FILTER
            if True: # not CCM.name:
                ## CAPEX PROFILING
                need_dict=alg_ccm2profileneed(CCM)

                if need_dict:
                    print ("NEED NOW: "+str(CCM.needs)+" active need: "+str(need_dict))
                    spaces[CCM.id].note_active_need(need_dict)


    ## ALGCHAIN OFFERS
    if 'algchain' in b:
        for CCM in alg_iter_tkos_space_ccms():
            #** recall CCM can be updated in place

            ## OFFERS / CAPEX MATCHMAKER
            offers=alg_algchain_offers(CCM,active_need=spaces[CCM.id].active_need)

            if offers:
                ## SELECT BEST OFFER
                offer=alg_select_best_offer(CCM,offers,active_need=spaces[CCM.id].active_need)

                if offer:
                    ## ALG EXE
                    results=alg_execute_offer(CCM,offer)
                    spaces[CCM.id].note_results(results)

    ## CCM + UI

    print ("[info] tkos algs meta: "+str(meta))

    VADMIN.save_VWORLD(TKW)  #*use firm save for now

    return




if __name__=='__main__':
    branches=['step_through_tkos_usage_v1']
    for b in branches:
        globals()[b]()
        
       



































































