import sys,os
import re
import json
import copy
import uuid
import datetime
import random
import codecs

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

## Keyword support
from gpt_index.indices.query.keyword_table.query import GPTKeywordTableGPTQuery
from gpt_index.indices.prompt_helper import PromptHelper
from gpt_index.data_structs.data_structs import KeywordTable

## Vector support
from gi_methods import GPTINDEX_Interface

from ystorage.ystorage_handler import Storage_Helper


#0v1#  JC  Mar  6, 2023  Start outline

"""
    GPT ALGS
    - keep this rather NLP stand-alone (vs gi_methods.py)
    - wrap all gpt
    - at least low level or common tasks ie:  keyword extraction

"""

## TODO:
#[ ] cache option
#[ ] optionally integrate with gi_methods

## Storage option cache for 'expensive' NLP

Storage=Storage_Helper(storage_dir=LOCAL_PATH+"../storage_dbs")
Storage.init_db('keyword_nlp')

class GPT_Engine(object):
    def __init__(self):
        self.GPTINDEX=None
        self.Keyworder=None
        return
    
    def extract_keywords(self,content):
        ## gpt_index.indices.query.query.py
        #OPTIONS from gpt_index> GPT, regex, RAKE
        was_cached=False
        keywords=[]
        
        ## CACHE
        dd=Storage.db_get(content,'keywords',name='keyword_nlp')
        if dd:
            was_cached=True
            keywords=dd.get('keywords',[])

        if not keywords:
            if not self.Keyworder:
                self.Keyworder=GPTKeywordTableGPTQuery(index_struct=KeywordTable, prompt_helper=PromptHelper)
    
            print ("[info] extracting keywords using OpenAI GPT full query (credits--)")
            options=['GPT','regex','RAKE']
            if 'GPT' in options:
                # I think it uses nltk due to this :
                #** [nltk_data]   Package stopwords is already up-to-date!
                keywords=self.Keyworder._get_keywords(content, verbose=False)
            
        ## CACHE
        if not was_cached and keywords:
            dd={}
            dd['keywords']=keywords
            Storage.db_put(content,'keywords',dd,name='keyword_nlp')
        return keywords
    
    def vectorize_blobs(self,blobs):
        if not self.GPTINDEX: self.GPTINDEX=GPTINDEX_Interface()
        return self.GPTINDEX.vectorize(blobs)
    
    def cosine_similarity(self,vector1,vector2):
        if not self.GPTINDEX: self.GPTINDEX=GPTINDEX_Interface()
        # sort by dictionary keys' value   sorted_events = sorted(events, key=lambda x: x['topic_cosine_similarity'], reverse=False)
        return self.GPTINDEX.cosine_similarity(vector1,vector2)


def dev_gpt():
    question='Will Incyte message around the QD form?'

    print ("[dev] fetch keywords from: "+str(question))
    GPT=GPT_Engine()
    keywords=GPT.extract_keywords(question)
    
    print ("[dev] got keywords: "+str(keywords))

    return



if __name__=='__main__':
    branches=['dev_gpt']
    for b in branches:
        globals()[b]()
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
