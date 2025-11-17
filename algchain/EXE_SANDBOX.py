import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
from AN_ALG import ALG_HELPER
sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Mar 22, 2023  Setup


'''
    EXECUTION SANDBOX
    - hard code alg branches here for now but ideally cleaner
'''

## SAMPLE WAYS TO RUN
#1)  get alg_name as function assumed exist and pass all variables
#            results=globals()[alg_name](**kwargs)

def alg_add_name_attribute_to_ccm(CCM=None,*args,**kwargs):
    results=None
    if CCM and not CCM.name:
        CCM['name']=CCM.id # AUTO
        # REMOVE NEED (not here because that asssumes you know the need->offer path)
    results={'status':'name added to CCM: '+str(CCM)}
    return results


def execute_alg_in_sandbox(*args,**kwargs):
    #? CCM, ALG, algname, algchain
    #? imports/env
    results={}

    if 'alg_name' in kwargs:
        alg_name=kwargs.pop('alg_name','')
        if alg_name:
            ## Assume alg_name is a function
            results=globals()[alg_name](**kwargs)
    return results

def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































