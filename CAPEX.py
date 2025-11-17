import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
from algchain.THE_ALGCHAIN import THE_ALGCHAIN

sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Mar  2, 2023  Setup


'''
    CAPEX
'''

# Global for now
ALGCHAIN=THE_ALGCHAIN()

def run_local_algchain_alg2(CCM):
    global ALGCHAIN
    results=ALGCHAIN.run_alg('alg2',CCM=CCM)
    return results


class THE_CAPEX(object):
    def __init__(self):
        return

    def ping(self):
        return True
    
    def touch_algchain(self,ALGCHAIN):
        alive=ALGCHAIN.ping()
        return alive

    def profile_need(self,CCM,hint=''):
        ## profile_capability
        need_dict={}
        return need_dict

    def matchmaker_compile_offers(self,CCM,ALGCHAIN=None,hint=''):
        ## Matchmaker really
        #  offer={'alg_name':'alg2','alg_version':'0v1','alg_uuid':'1234','alg_params':{}}
#      
        offers=[]
        ## Big lookup or hard code
        #** odd to suggest alg to run here but ok
        if 'needs_name' in str(CCM.needs):
            offer={'alg_name':'alg_add_name_attribute_to_ccm','alg_version':'0v1','alg_uuid':'1234','alg_params':{}}
            offers.append(offer)
        return offers

    def TODO_profile_capability(self):
        return

    def TODO_profile_meta(self):
        return


#    def resolve_need(self,CCM,hint=''):
#        this_is_algchain=kk_
#        # Used by simplest realized but can remove likely
#        if hint=='run_local_capex_alg':
#            CCM['field2']=run_local_algchain_alg2(CCM)
#        elif hint=='run_algchain_alg1':
#            CCM['field2']=ALGCHAIN.run_alg('run_algchain_alg1',CCM=CCM)
#        else:
#            pass
#        return CCM
#
#    def TODO_register_capability(self): 
#        return
#    
#    def TODO_profile_capability(self):
#        return

## ALG stuff moved elsewhere
#    def TODO_algchain_interface(self):
#        return
#    def TODO_matchmaker_alg(self):
#        return
    


def dev1():
    CAPEX=THE_CAPEX()

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































