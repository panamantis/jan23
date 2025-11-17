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

'''
    EVENT HORIZON
    - is a CCM
    - is the 'Helper'
    - activity listener
    *see event_entrypoint for details.

'''

class BASE_TKAPI(E_CCM):
    def __init__(self, name='', id='',dd={},*args, **kwargs):
        super(BASE_TKAPI,self).__init__(name=name,id=id,dd=dd)
        return


def run_tkapi_as_core_endpoint():
    TKAPI=BASE_TKAPI()
    TKAPI.launch_as_endpoint()
    return


def dev_tkapi():
    print ("> BIG LIST OF TKAPI CAPABILITIES")

    a=[]
    a+=['sauron.self_test']

    a+=['ccm.crud']

    a+=['event_horizon.listen']

    a+=['capex.profile']
    a+=['capex.algchain.register']
    a+=['capex.algchain.execute']

    a+=['vworlds.list']

    a+=['process.execute_branches']
    a+=['process.tkos']

    a+=['process.new_user']
    a+=['process.capability']

    #CRUD+LIST
    a+=['process.LIST_BASED.ccms']
    a+=['process.LIST_BASED.vworlds']
    a+=['process.LIST_BASED.algchain.ccms.algs']

    a+=['dev.converge']

    return


def dev_external_paths():
    print ("You've done these elsewhere but never via controlled api")

    print ("SO: CCM_A, CCM_B, vworlds,  Other cases?")

    paths=[]

    paths+=['i am a new ccm_B.']
    paths+=['i am a new ccm_B. I run on a different machine.']
    paths+=['i am a new ccm_B. I save my index via TKAPI']
    paths+=['i am a new ccm_B. I capex profile via TKAPI']
    paths+=['i am a new ccm_B. I register with algchain']

    paths+=['i am a new ccm_A.']
    paths+=['ccm_A profiles their needs']
    paths+=['TKOS request for fulfillment']

    paths+=['i am a vworld_A. list vworlds']
    paths+=['list vworld_A.ccms']

    return



if __name__=='__main__':
    branches=['run_tkapi_as_core_endpoint']
    branches=['dev_tkapi']
    for b in branches:
        globals()[b]()
        
       



































































