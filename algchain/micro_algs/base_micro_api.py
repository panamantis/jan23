import sys,os
import re
import time
import json
import uuid
import datetime
import codecs

import openai  #python -m pip install -U openai
import configparser as ConfigParser

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from ystorage.ystorage_handler import Storage_Helper
from raw_gpt_engine.openai_api import OPENAI_Engine


#0v1#  JC  Apr  5, 2023  Base/common interface for apis

"""
"""

Storage=Storage_Helper(storage_dir=LOCAL_PATH+"../storage_dbs")
Storage.init_db('openai_messages')
Storage.init_db('openai_qa')


class BaseMicroAPI(object):
    def __init__(self):
        return
    
class LLMicroAPI(BaseMicroAPI):
    def __init__(self):
        super(LLMicroAPI,self).__init__()
        self.OPENAI=OPENAI_Engine()
        return

    def ask_single_question(self,question):
        meta={}
        results=None
        results=self.OPENAI.ask_chatgpt(question,cache=True) #has cache
        return results,meta

class NLPMicroAPI(BaseMicroAPI):
    #Use LLM option at class or lower level
    def __init__(self):
        super(NLPMicroAPI,self).__init__()
        return

    def extract_keywords(self,content):
        meta={}
        results=None
        return results,meta

    def vectorize_blobs(self,blobs):
        meta={}
        results=None
        return results,meta

    def cosine_similarity(self,vec1,vec2):
        meta={}
        results=None
        return results,meta


def dev1():
    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
