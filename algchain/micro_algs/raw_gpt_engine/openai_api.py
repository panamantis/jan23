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


#0v1#  JC  Mar  9, 2023  Start outline

"""
    OPENAI API
    - direct interface to openai
    - (see gi_methods)?
"""

## SET OPENAI KEY
Config = ConfigParser.ConfigParser()
Config.read(LOCAL_PATH+"config.ini")
OPENAI_KEY=Config.get('keys','openai')
openai.api_key = OPENAI_KEY


## TODO:
#[ ] cache option
#[ ] optionally integrate with gi_methods

Storage=Storage_Helper(storage_dir=LOCAL_PATH+"../storage_dbs")
Storage.init_db('openai_messages')
Storage.init_db('openai_qa')


class OPENAI_Engine(object):
    def __init__(self):
        return
    
    def send_message(self,messages):
        model="gpt-3.5-turbo"
        start_time=time.time()

        completion = openai.ChatCompletion.create(
          model=model,
          messages=messages
        )
        
        completion_id=completion['id'] #"id": "chatcmpl-6sC1xeZYOFxmUXLEVE0EtG0CTxIAf",
        
        ## CACHE
        dd={}
        #dd['id']=str(uuid.uuid4())  #or date or message id
        dd['id']=completion_id
        dd['runtime']=time.time()-start_time
        dd['messages']=messages
        dd['completion']=completion
        Storage.db_put(dd['id'],'messages',dd,name='openai_messages')
        return completion
    
    def ask_chatgpt(self,question,cache=True):
        #Ok to store twice
        if not question: return None

        question_id=question
        
        ## Load from cache?
        dd=Storage.db_get(question_id,'qna',name='openai_qa')
        
        if not dd:
            messages=[{"role": "user", "content": question}]
            completion=self.send_message(messages)
            
            for answer_choice in completion.get('choices',[]):
                answer=answer_choice['message']['content']
                break
            
            dd={}
            dd['question']=question
            dd['answer']=answer
            if cache:
                Storage.db_put(question_id,'qna',dd,name='openai_qa')
        else:
            answer=dd['answer']

        return answer
    
def dev_openai():
    OA=OPENAI_Engine()

    b=['low_level']
    b=['qna']

    if 'low_level' in b:
        completion = openai.ChatCompletion.create(
          model="gpt-3.5-turbo", 
          messages=[{"role": "user", "content": "Tell the world about the ChatGPT API in the style of a pirate."}]
        )
        print(completion)
        
    if 'qna' in b:
        question="Tell the world about the ChatGPT API in the style of a pirate."
        answer=OA.ask_chatgpt(question)
        print ("ANSWER: "+str(answer))

    return



if __name__=='__main__':
    branches=['dev_openai']
    for b in branches:
        globals()[b]()
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
