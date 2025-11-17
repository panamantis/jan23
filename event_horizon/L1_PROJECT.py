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

#0v1#  JC  May 30, 2023  Setup


'''
    L1 PROJECT DETAILS
    - yes, in code again
'''

def L1_top_notes():
    print (" > event_horizon (spawn all big modules)")
    print (" > TKOS cycle alchain")
    print ("  > CCM capability registry")

    l1_caps=[]
    l1_caps+=['has_base_eccm']
    l1_caps+=['has_sauron']          #must be run
    l1_caps+=['has_event_horizon']   #Spawns all other modules
    l1_caps+=['has_algchain']

    l1_caps+=['alg_register_capability']
    l1_caps+=['alg_execute_capability']

    print ("EXPOSE AS API? TKAPI?")


    return


def capability_rollup_vs_top_down_abstraction():

    ## Try different abstraction-level syntax

    print ("[[START]]")
    print ("[[SAURON]]")
    print ("[event_horizon]")
    print ("[TKAPI]")

    print ("[[PROCESSES]]")
    print ("[[ENTRYPOINTS]]")


    print ("SAURON:  boots all below")

    print ("CCM: single capability unit")
    print ("PATH EXES:  run something")
    print ("TKAPI:  single interface at algs")
    print ("TKOS:   CAPEX + ALGCHAIN")

    return

def long_path_sample():
    print ("WHAT ACCUMULATES THESE CAPABILITIES? -- std ccm caps i suppose")

    ccm_name='start_mostly'

    path_capabilities=[]

    path_capabilities+=['sauron boots to tkapi']
    print ("> SAURON")
    print ("> TKAPI")

    path_capabilities+=['event_horizon listens and module launches']
    print ("> event_horizon")

    path_capabilities+=['tkos boots capex, algchain does sample exchange']

    print ("You now have a basic TK infrasturcture running")

    return

def path_collection():
    print ("Group by type or just treat as single ccms ok.")

    ccm_name='sauron_self_test'
    path_capabilities=[]
    path_capabilities+=['touch major modules']
    path_capabilities+=['try recent process']

    ccm_name='external ccm_A uses ccm_B registered capability'
    path_capabilities=[]

    return

def top_capability_index_ccm():
    TI=E_CCM()
    TI.name='top_index'
    TI.id='top_index'
    TI.init()

    print ("[define] path capability= obj+alg")

    overall_cap=0 #(obj,alg)|(obj,alg) is set of all possible capabilities
    
    path_capabilities=[]
    path_capabilities+=['START_SAURON']
    path_capabilities+=['START_EVENT_HORIZON']

    path_capabilities+=['EVENT_HORIZON.START_TKAPI']
    path_capabilities+=['EVENT_HORIZON.START_TKOS']

    path_capabilities+=['EVENT_HORIZON.PLINKA']  #Every entrypoint or process or path


    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































