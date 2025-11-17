import os,sys
import uuid
import copy
import re
import collections
import json
import random

from CCM import A_CCM

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

## **storeall.py for db integration
from ystorage.ystorage_handler import Storage_Helper
#from db_interface_plus import Database_Base

#0v1#  JC  Mar  2, 2023  Setup

'''
    VWORLD
'''
## TODO:
#- storeall for db support

VSTORAGE=Storage_Helper(storage_dir=LOCAL_PATH+'storage_dbs')
VSTORAGE.init_db(name='vworlds')

class A_VWORLD(A_CCM):
    def __init__(self,name='',id='',dd={},auto_db_init=True):
        given_dd=copy.deepcopy(dd)
        super(A_VWORLD,self).__init__(name=name,id=id,dd=dd)
        self.ccms={}

        if given_dd:  # load from given dd 
            self.load(dd)
        elif auto_db_init:
            # Load from db
            self.auto_init()
        return

    ## BASE CCM covers sets, gets, dumps
    
    def iter_ccms(self):
        for id in self.ccms:
            yield self.ccms[id]
        return
    
    def add_ccms(self,ccms):
        for ccm in ccms:
            self.ccms[ccm.id]=ccm
        return
    
    def dump(self):
        dd=self.dd
        ## Dump CCMS
        dd['ccms']={}
        for id in self.ccms:
            dd['ccms'][id]=self.ccms[id].dump()
        return dd

    def load(self,dd):
        ccm_dicts=dd.pop('ccms',{})
        self.dd=dd
        self.id=dd['id']

        ## Load CCMS back from dicts
        for ccm_id in ccm_dicts:
            ccm=A_CCM(dd=ccm_dicts[ccm_id])
            self.ccms[ccm.id]=ccm
        return

    def auto_init(self):
        global VStorage
        ## VWORLD ADMIN GOOD FOR SAVE BUT LOAD DIRECTLY
        dd=VSTORAGE.db_get(self.id,'vworlds',name='vworlds')
        if dd:
            print ("[debug] yes, auto init from db: "+str(self.id))
            if not dd.get('id','') == self.id:
                raise Exception('id mismatch')
            self.load(dd)
        return


class VWORLD_ADMIN(object):
    def __init__(self):
        self.Storage=Storage_Helper(storage_dir=LOCAL_PATH+'storage_dbs')
        self.Storage.init_db(name='vworlds')
        return
    
    def vworld_exists(self,vworld_id):
        is_exists=False
        dd=self.Storage.db_get(vworld_id,'vworlds',name='vworlds')
        if dd: is_exists=True
        return is_exists

    def query_world(self,name=''):
        return A_VWORLD(name=name)

    def iter_vworlds(self):
        yield 'simplest1'
        return

    def save_VWORLD(self,VWORLD):
        # save vworld but more importantly individual ccms
        # see storall.py
        dd=VWORLD.dump()
        self.Storage.db_put(dd['id'],'vworlds',dd,name='vworlds')
        print ("[info] saved vworld: "+str(dd['id']))
        return

    def get_VWORLD(self,vworld_id):
        VWORLD=None
        dd=self.Storage.db_get(vworld_id,'vworlds',name='vworlds')
        if dd:
            VWORLD=A_VWORLD(dd=dd)

        return VWORLD


    
def interface_get_vworld(world_name=''):
    SPAWNER=VWORLD_ADMIN()
    VWORLD=SPAWNER.query_vworld(name=world_name)
    return VWORLD


def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































