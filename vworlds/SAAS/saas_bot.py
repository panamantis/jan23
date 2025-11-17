import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
#sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  May 12, 2023  Setup


'''
    SAAS BOT
'''

## Recall:  2-step, small bites, keep all in code.



class CCM_Template():
    def __init__(self):
        self.needs=[]
        return

    def exhaust_activity(self):
        print ("> activity ~ process map")
        return

    def profile_capability(self):
        print ("needs> "+str(self.needs))
        print ("offers> "+str(self.offers))
        return

    def iter_needs(self):
        for needs in self.needs:
            yield needs
        return

class Abstract_Target(CCM_Template):
    def __init__(self):
        super(Abstract_Target,self).__init__()
        return

class SAAS_CCM(CCM_Template):

    def __init__(self):
        super(SAAS_CCM,self).__init__()
        return

    def iter_active_targets(self):
        yield Abstract_Target()
        return

class Abstract_Need_Pool():
    def __init__(self):
        self.pool=[]
        return

    def pop_next_need(self):
        need=None
        if self.pool:
            need=self.pool.pop(0)
        return need


def run_saas_bot():

    SBOT=SAAS_CCM()

    Needs=Abstract_Need_Pool()

    print (">  see saas_base for overall process map")
    print (">  FIRST IS NEEDS BASED APPROACH. Needs drive process")

    print ("CAPABILITY DEFINITIONS")
    print ("NEED DRIVEN PROCESSES")

    while True:
        need_pool=Abstract_Need_Pool()

        b=[]
        b+=['saas drives action']
        b+=['target drives action'] #User requests

        b+=['DO A CAPABILITY PROFLIE (needs + offers + state etc)']
        b+=['review all system needs -- which drive action']

        ## TARGETS BASIS
        for Target in SBOT.iter_active_targets():
            print ("> target: "+str(Target))
            print ("TARGET HAS NEEDS: "+str(Target.needs))

        ## SAAS BASIS
        print ("[saas] ")
        for Need in SBOT.iter_needs():
            print ("> SAAS has need: "+str(Need))


        ## NEED POOL
        # (recall, FSM can arise later)
        print ("Take a process step...")
        print ("(need driven system)")
        active_need=need_pool.pop_next_need()


        # print ("++++++ EMBRACE IT can take a while to get here but then let it roll!")
        product={}
        ## ALGS

        if not 'has_product' in ['has_product']:
            product['description']='mirror of customer showing incremental dict info analysis'


        ## PROCESS MAP
        SBOT.exhaust_activity()


        break


    return


def dev_saas_algs():

    ## Where branches comes in
    #**embrace capability statements since can be gpt interpreted in the future

    print ("<recall> saas_base has system-wide saas considerations")
    b=[]
    b+=['target_is_ccm']

    ######################
    # ASSEMBLING PRODUCT #
    ######################
    #

    b+=['product_is_mirror_of_target']

    b+=['1)  profile target (meta) put details in product']
    b+=['2)  profile target (capability) put need/offer details in product'] #Yes, this is recursive

    ## (saas top items continued...)
    b+=['3)  product will be a pdf report']
    b+=['4)  product will be delivered via saleor webpage']

    ## FANCY ALGS
    #- focus on jons' existing
    fancy_algs_needs=[]

    ## Target.dump_dict() for analysis
    tdict={}
    tdict['name']='The Old Spagetti Factory'
    tdict['city']='Toronto'

    ##  Hard coding responses is fine
    algs=[]
    algs+=['business_name2gmaps_url']
    algs+=['classify_record']
    algs+=['create_draft_report']

    ##  Instance class type
    if 'classify_record' in algs:
        tdict['class_type']='business'
        tdict['record_type']='pasta restaurant'

    ## Auto add algs/needs for business
    if 'business' in tdict.get('class_type',''):
        algs+=['source_business_reviews']
        algs+=['business_name2place_id']


    if 'business_name2gmaps_url' in algs:
        tdict['gmaps_url']='https://www.google.ca/maps/place/The+Old+Spaghetti+Factory/@43.6500409,-79.3916472,15z/data=!4m10!1m2!2m1!1spasta+rest!3m6!1s0x89d4cb2e7151f50f:0x9d5efffd9c675954!8m2!3d43.6469889!4d-79.3743444!15sCgpwYXN0YSByZXN0WgwiCnBhc3RhIHJlc3SSARJpdGFsaWFuX3Jlc3RhdXJhbnSaASNDaFpEU1VoTk1HOW5TMFZKUTBGblNVTlNkbG90TTFoUkVBReABAA!16s%2Fg%2F1tdchbtr'

    fancy_algs_needs+=['expose_base_alg_places_functions_on_z800']
    if 'business_name2place_id' in algs:
        tdict['gmaps_place_id']='' #See z800 alg_places endpoint should be exposed

    if tdict.get('gmaps_place_id','') and not tdict.get('business_reviews',[]):
        fancy_algs_needs+=['expose_base_alg_places_function_REVIEWS_on_z800']

    if 'create_draft_report' in algs:
        fancy_algs_needs+=['create_draft_report']


    ## Every function has capability (needs + offers)
    #[ ] good basic checklist requirement
    for aa in fancy_algs_needs:
        print ("FANCY ALG NEED (aka continue here): "+str(aa))

    ## STANDARDIZE
    output={}
    meta={}
    return output,meta




if __name__=='__main__':
    branches=['run_saas_bot']
    branches=['dev_saas_algs']
    for b in branches:
        globals()[b]()
        
       



































































