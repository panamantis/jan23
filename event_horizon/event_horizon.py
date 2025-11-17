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

class Event_Horizon(E_CCM):
    def __init__(self, name='', id='',dd={},*args, **kwargs):
        super(Event_Horizon,self).__init__(name=name,id=id,dd=dd)
        self.exhausts=[]
        return

    def init(self):
        #self.needs['layer1']=['broadcast','listen','respond']
        self.needs['layer1_universal_listener']={}
        self.algs['layer1_universal_listener']=self.layer1_universal_listener
        return

    ## Layer algchain?  Suppose separate module is ok.

    def layer1_universal_listener(self,givens):
        ## PROCESSES EXHAUSTS AKA LISTENS TO ALL CCMS
        self.exhausts+=givens
        print ("[listener] "+str(givens))
        return


def dev1():
    EH=Event_Horizon()
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































