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

from micro_algs.base_micro_api import LLMicroAPI
from micro_algs.base_micro_api import NLPMicroAPI


#0v1#  JC  Apr  5, 2023  Setup


'''
    ALGCHAIN API
    - flask?
'''


class ALGCHAIN_API_HELPER(object):
    def __init__(self):
        self.apis={}
        self.auto_load_all_api_capabilities()
        return

    def ping(self):
        return True

    def auto_load_all_api_capabilities(self):
        self.apis['LLMicroAPI']=LLMicroAPI()
        self.apis['NLPMicroAPI']=NLPMicroAPI()
        return

    def generic_call(self,api_name,api_method,*args,**kwargs):
        meta={}
        results=None
        if api_name in self.apis:
            api=self.apis[api_name]
            if hasattr(api,api_method):
                results,meta=getattr(api,api_method)(*args,**kwargs)
            else:
                meta['error']="api_method %s not found in %s" % (api_method,api_name)
        else:
            meta['error']="api_name %s not found" % (api_name)
        return results,meta

    def review_capabilities(self):
        return

    def auto_load_specific_api_capability(self):
        return

    def capex_match_params2method(self,params):
        dd={}
        if 'question' in params:
            dd['api_name']='LLMicroAPI'
            dd['api_method']='ask_single_question'
            dd['api_input']=params['question']

        return dd




def dev1():
    print ("Converge on codebase including common microservice capabilities")

    question='What is the tallest building in the world?'

    API=ALGCHAIN_API_HELPER()

    results,meta=API.generic_call('LLMicroAPI','ask_single_question',question)

    print ("[given]: %s" % question+" got: %s" % results)

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































