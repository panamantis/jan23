import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Mar  2, 2023  Setup


'''
    ALG HELPER:
    - could be within ALGCHAIN but focus more on imports, calls, functional
      (whereas ALGCHAIN is larger comm channel)
    AN ALG
'''

def specific_alg_within_algchain():
    return "Hello from algchain alg"

def alg_that_incrementally_improves():
    return "Hello from algchain alg"


class ALG_HELPER(object):
    def __init__(self):
        return

    def run_alg(self,alg_name,CCM=None):
        results=None

        if alg_name=='run_algchain_alg1':
            resutls=specific_alg_within_algchain()

        return results,CCM

    def ping(self):
        return True


def a_generic_alg(*args,**kwargs):
    results={}

    b=[]
    
    ## FEATURE LEVELS
    if '0' in b: pass
    if '1' in b: pass
    if '2' in b: pass
    if '3' in b: pass
    if '4' in b: pass

    return results


def dev1():

    CAPEX=THE_CAPEX()

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































