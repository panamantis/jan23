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


#0v1#  JC  Mar  2, 2023  Setup


'''
    ALGCHAIN
'''

print ("ALGCHAIN == CAPABILITY MARKETPLACE")


class THE_ALGCHAIN(object):
    def __init__(self):
        self.algs={}

        self.ALG_HELPER=ALG_HELPER()
        self.ALG_HELPER.ping()

        return

    def init_algs(self):
        #self.alg['alg2']=AN_ALG()
        return

    def ping(self):
        return True

    def run_alg(self,alg_name,CCM=None):
        results,CCM=self.ALG_HELPER.run_alg(alg_name,CCM=CCM)
        return results,CCM
    
    def TODO_self_matchmaker(self):
        return
    
    def TODO_big_indexer_of_algs(self):
        return
    
    def TODO_isa_graph_maybe(self):
        return
    
    def TODO_capability_marketplace(self):
        return
    


def dev1():
    CAPEX=THE_CAPEX()

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































